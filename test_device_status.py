import device_monitor
import pytest

devices = [
    {
        "id": 101,
        "name": "Laser Controller",
        "temperature": 42.5,
        "online": True
    },
    {
        "id": 102,
        "name": "Cooling Unit",
        "temperature": 78.2,
        "online": False
    }
]

def test_filter_devices_by_status_returns_only_ok_devices(monkeypatch):
    # Příprava
    def get_test_devices():
        return devices

    monkeypatch.setattr(device_monitor, "get_devices", get_test_devices)

    # Volání testované funkce
    result = device_monitor.filter_devices_by_status("OK")

    # Ověření výsledku
    assert result == [devices[0]]


def test_filter_devices_by_status_raises_value_error_for_invalid_status():
    with pytest.raises(ValueError):
        device_monitor.filter_devices_by_status("UNKNOWN")


def test_filter_devices_by_status_returns_empty_list_when_no_devices_match(monkeypatch):
    # Příprava
    def get_test_devices():
        return devices

    monkeypatch.setattr(device_monitor, "get_devices", get_test_devices)

    # Volání testované funkce
    result = device_monitor.filter_devices_by_status("WARNING")

    # Ověření výsledku
    assert result == []

def test_load_devices_from_json_rejects_invalid_second_device(tmp_path):
    file_path = tmp_path / "devices.json"
    file_path.write_text(
        """
[
  {
    "id": 101,
    "name": "Laser Controller",
    "temperature": 42.5,
    "online": true
  },
  {}
]
""".strip(),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match=r"^Missing required key: id$"):
        device_monitor.load_devices_from_json(file_path)