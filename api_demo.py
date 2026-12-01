import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from device_monitor import validate_devices


def load_devices_from_url(url):
    with urlopen(url, timeout=5) as response:
        status = response.status
        devices = json.load(response)

    validate_devices(devices)
    return status, devices


if __name__ == "__main__":
    url = "http://127.0.0.1:8000/devices.json"
    try:
        status, devices = load_devices_from_url(url)

    except HTTPError as error:
        print(f"HTTP error {error.code}: {error.reason}")

    except URLError as error:
        print(f"Connection error: {error.reason}")

    except json.JSONDecodeError:
        print("Response contains invalid JSON.")

    except ValueError as error:
        print(error)

    else:
        print("HTTP status:", status)
        print("Device count:", len(devices))
        print("First device:", devices[0]["name"])