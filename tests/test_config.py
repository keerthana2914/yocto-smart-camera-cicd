
import json
from pathlib import Path

# Locate the project configuration file
CONFIG_FILE = Path(__file__).parent.parent / "config" / "yocto_config.json"


def load_config():
    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def test_config_file_exists():
    assert CONFIG_FILE.exists()


def test_yocto_release():
    config = load_config()
    assert config["yocto_release"] == "Scarthgap"


def test_machine():
    config = load_config()
    assert config["machine"] == "raspberrypi4"


def test_camera_sensor():
    config = load_config()
    assert config["camera_sensor"] == "IMX219"


def test_video_resolution():
    config = load_config()
    assert config["video_resolution"] == "1280x720"


def test_video_codec():
    config = load_config()
    assert config["video_codec"] == "H264"


def test_streaming_protocol():
    config = load_config()
    assert config["streaming_protocol"] == "RTSP"

