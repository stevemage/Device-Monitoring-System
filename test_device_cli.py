import subprocess
import sys
import pytest
from pathlib import Path
from device_cli import main

project_dir = Path(__file__).resolve().parent


def test_count_prints_zero_when_no_devices_match(tmp_path):
    no_warning_device = tmp_path / "no_warning_device.json"
    no_warning_device.write_text('[{"id": 101,"name": "Laser Controller","temperature": 42.5,"online": true}]', encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "device_cli.py", str(no_warning_device), "WARNING", "--count"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == "0\n"


def test_count_prints_one_when_one_device_matches(tmp_path):
    one_ok_device = tmp_path / "one_ok_device.json"
    one_ok_device.write_text('[{"id": 101,"name": "Laser Controller","temperature": 42.5,"online": true}]', encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "device_cli.py", str(one_ok_device), "OK", "--count"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == "1\n"


def test_cli_rejects_invalid_status(tmp_path):
    invalid_file = tmp_path / "invalid-structure.json"
    invalid_file.write_text("[]", encoding="utf-8")

    result = subprocess.run(
    [sys.executable, "device_cli.py", str(invalid_file), "UNKNOWN"],
    cwd=project_dir,
    capture_output=True,
    text=True,
    )

    assert result.returncode == 2
    assert "invalid choice" in result.stderr
    assert "UNKNOWN" in result.stderr


@pytest.mark.parametrize(
    ("file_content", "expected_message"),
    [
        (None, "File not found."),
        ('{"devices":', "Source contains invalid JSON."),
        ("{}", "Expected a list of devices."),
    ],
    ids=["missing-file", "invalid-json", "invalid-structure"],
)

def test_cli_returns_error_for_invalid_source(tmp_path, file_content, expected_message):
    invalid_file = tmp_path / "devices.json"

    if file_content is not None:
        invalid_file.write_text(file_content, encoding="utf-8")

    result = subprocess.run(
    [sys.executable, "device_cli.py", str(invalid_file), "OK"],
    cwd=project_dir,
    capture_output=True,
    text=True,
    )

    assert result.returncode == 1
    assert expected_message in result.stderr
    assert result.stdout == ""


def test_main_returns_error_for_missing_file(tmp_path, capsys):
    missing_file = tmp_path / "missing-devices.json"

    exit_code = main([str(missing_file), "OK"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "File not found." in captured.err
    assert captured.out == ""


def test_cli_rejects_ids_and_count_before_loading_source(tmp_path):
    missing_file = tmp_path / "missing-devices.json"

    result = subprocess.run(
        [sys.executable, "device_cli.py", str(missing_file), "OK", "--count", "--ids"],
        cwd=project_dir,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 2
    assert "Cannot use both switches --count and --ids." in result.stderr
    assert result.stdout == ""