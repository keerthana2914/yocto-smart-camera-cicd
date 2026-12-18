import subprocess


def test_video_source():
    result = subprocess.run(
        ["gst-inspect-1.0", "videotestsrc"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "videotestsrc" in result.stdout


def test_h264_encoder():
    result = subprocess.run(
        ["gst-inspect-1.0", "x264enc"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "x264enc" in result.stdout


def test_h264_parser():
    result = subprocess.run(
        ["gst-inspect-1.0", "h264parse"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "h264parse" in result.stdout

def test_gstreamer_video_pipeline():
    command = [
        "gst-launch-1.0",
        "videotestsrc",
        "num-buffers=30",
        "!",
        "videoconvert",
        "!",
        "video/x-raw,width=1280,height=720,framerate=30/1",
        "!",
        "x264enc",
        "speed-preset=ultrafast",
        "tune=zerolatency",
        "!",
        "h264parse",
        "!",
        "fakesink"
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=30
    )

    assert result.returncode == 0, (
        "GStreamer pipeline failed: " + result.stderr
    )
