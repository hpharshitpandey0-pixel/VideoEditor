from HyperFrames import HyperFramesEngine


def main():
    # Initialize the HyperFrames engine (30 fps, vertical 1080x1920 layout)
    engine = HyperFramesEngine(fps=30, resolution=(1080, 1920))

    # Add documentary beats / script scenes
    engine.add_scene("00:00", "archive_photo", "How one bad trade crashed Wall Street.")
    engine.add_scene(
        "00:05", "animated_chart", "The Dow plunged 22.6% on Black Monday."
    )

    # Render video project with voiceover
    engine.render_project(audio_path="voiceover.mp3", output_path="documentary.mp4")


if __name__ == "__main__":
    main()
