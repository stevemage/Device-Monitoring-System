import subprocess
import sys
from pathlib import Path


def test_count_prints_zero_when_no_devices_match():
    project_dir = Path(__file__).resolve().parent

    result = subprocess.run(
        [sys.executable, "device_cli.py", "devices.json", "WARNING", "--count"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == "0\n"


def test_count_prints_one_when_one_device_matches():
    project_dir = Path(__file__).resolve().parent

    result = subprocess.run(
        [sys.executable, "device_cli.py", "devices.json", "OK", "--count"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == "1\n"