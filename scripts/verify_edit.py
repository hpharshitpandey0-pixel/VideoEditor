#!/usr/bin/env python3
"""Verify a rendered video against my-personal-editor pacing and audio targets."""
import argparse
import json
import math
import os
import re
import statistics
import struct
import subprocess
import tempfile
import wave


def probe_video(path: str) -> dict:
    out = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-show_entries", "stream=codec_type,width,height,avg_frame_rate",
        "-of", "json", path
    ]).decode()
    data = json.loads(out)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    return {
        "duration_s": round(float(data["format"]["duration"]), 2),
        "width": v.get("width"),
        "height": v.get("height"),
        "fps": v.get("avg_frame_rate"),
        "has_audio": a is not None,
    }


def measure_cuts(path: str, duration_s: float, max_scan_s: float = 120.0) -> dict:
    scan_s = min(duration_s, max_scan_s)
    res = subprocess.run(
        ["ffmpeg", "-v", "info", "-t", str(scan_s), "-i", path, "-vf", "scdet=t=12", "-f", "null", "-"],
        capture_output=True, text=True
    )
    times = [float(m.group(1)) for m in re.finditer(r"lavfi\.scd\.time:\s*([\d\.]+)", res.stderr)]
    gaps = [round(times[i] - times[i - 1], 3) for i in range(1, len(times))]
    return {
        "scan_s": round(scan_s, 2),
        "cuts_count": len(times),
        "cuts_per_min": round(len(times) / (scan_s / 60.0), 1) if scan_s > 0 else 0.0,
        "median_gap_s": round(statistics.median(gaps), 2) if gaps else None,
        "max_gap_s": round(max(gaps), 2) if gaps else None,
    }


def measure_audio(path: str, duration_s: float, max_scan_s: float = 120.0) -> dict:
    scan_s = min(duration_s, max_scan_s)
    res = subprocess.run(
        ["ffmpeg", "-v", "info", "-t", str(scan_s), "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True
    )
    m_i = re.findall(r"I:\s*(-?[\d\.]+)\s*LUFS", res.stderr)
    m_tp = re.findall(r"Peak:\s*(-?[\d\.]+)\s*dBFS", res.stderr)
    m_lra = re.findall(r"LRA:\s*([\d\.]+)\s*LU", res.stderr)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name
    try:
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-t", str(scan_s), "-i", path, "-ac", "1", "-ar", "16000", "-sample_fmt", "s16", wav_path],
            check=True
        )
        with wave.open(wav_path, "rb") as w:
            raw = w.readframes(w.getnframes())
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    bin_size = 160  # 10 ms
    rms_db = []
    for i in range(0, len(samples) - bin_size, bin_size):
        chunk = samples[i:i + bin_size]
        ms = sum(x * x for x in chunk) / bin_size
        rms_db.append(10 * math.log10(max(ms, 1e-6) / (32768.0 ** 2)))

    onsets = []
    for i in range(15, len(rms_db)):
        base = statistics.median(rms_db[i - 15:i - 2])
        if rms_db[i] - base >= 9.0 and rms_db[i] > -28.0:
            t = i * 0.01
            if not onsets or (t - onsets[-1]) > 0.25:
                onsets.append(t)

    return {
        "lufs": float(m_i[-1]) if m_i else None,
        "true_peak_db": float(m_tp[-1]) if m_tp else None,
        "lra_lu": float(m_lra[-1]) if m_lra else None,
        "transients_per_min": round(len(onsets) / (scan_s / 60.0), 1) if scan_s > 0 else 0.0,
    }


def evaluate(report: dict, mode: str) -> list[str]:
    warnings = []
    a = report.get("audio") or {}
    lufs = a.get("lufs")
    tp = a.get("true_peak_db")
    tpm = a.get("transients_per_min", 0)

    if mode == "16x9":
        if lufs is not None and not (-19.5 <= lufs <= -14.5):
            warnings.append(f"LUFS {lufs} outside 16:9 target (-19.5 to -14.5)")
        if tpm < 50:
            warnings.append(f"Transient density {tpm}/min below 16:9 SFX+VO target (>=50/min)")
    else:
        if lufs is not None and not (-16.0 <= lufs <= -11.0):
            warnings.append(f"LUFS {lufs} outside 9:16 target (-16.0 to -11.0)")
        if tpm < 95:
            warnings.append(f"Transient density {tpm}/min below 9:16 SFX+VO target (>=95/min)")

    if tp is not None and tp > -0.5:
        warnings.append(f"True peak {tp} dBFS risks clipping (target <= -1.0 dBTP)")
    return warnings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("video", help="Path to rendered video file")
    parser.add_argument("--mode", choices=["16x9", "9x16"], default="16x9")
    parser.add_argument("--max-scan", type=float, default=90.0)
    args = parser.parse_args()

    info = probe_video(args.video)
    cuts = measure_cuts(args.video, info["duration_s"], args.max_scan)
    audio = measure_audio(args.video, info["duration_s"], args.max_scan) if info["has_audio"] else None
    report = {"video": info, "cuts": cuts, "audio": audio}
    report["warnings"] = evaluate(report, args.mode)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
