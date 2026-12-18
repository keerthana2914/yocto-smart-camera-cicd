from pathlib import Path

# Define Yocto configuration file paths
YOCTO_DIR = Path(__file__).parent.parent / "yocto" / "conf"

LOCAL_CONF = YOCTO_DIR / "local.conf"
BBLAYERS_CONF = YOCTO_DIR / "bblayers.conf"


def test_local_conf_exists():
    assert LOCAL_CONF.exists()


def test_bblayers_conf_exists():
    assert BBLAYERS_CONF.exists()


def test_machine_configuration():
    content = LOCAL_CONF.read_text()
    assert 'MACHINE = "raspberrypi4"' in content


def test_distro_configuration():
    content = LOCAL_CONF.read_text()
    assert 'DISTRO ?= "poky"' in content


def test_gstreamer_package():
    content = LOCAL_CONF.read_text()
    assert 'IMAGE_INSTALL:append = " gstreamer1.0"' in content


def test_bblayers_configuration():
    content = BBLAYERS_CONF.read_text()

    assert "BBLAYERS ?=" in content
    assert "/meta" in content
    assert "/meta-poky" in content
    assert "/meta-raspberrypi" in content
