# Device Monitoring System

A Python command-line tool that loads device data from a local JSON file or an HTTP endpoint, validates the records, and lists devices that match a requested status.

## Quick start

Run these commands from the repository root. The CLI uses the Python standard library.

```powershell
python device_cli.py devices.json OK
```

With the included sample data, the output is:

```text
Laser Controller
```

The accepted filters are `OK`, `WARNING`, and `OFFLINE`. If the source loads successfully and no devices match, the CLI prints `No matching devices found.`

```powershell
python device_cli.py --help
```

```powershell
python device_cli.py devices.json OK --count
```
Use --count to print only the number of matching devices. If no devices match, the command prints 0.

## Load data over HTTP

Start a local HTTP server from the repository root:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

In a second terminal, run:

```powershell
python device_cli.py http://127.0.0.1:8000/devices.json OK
```

This uses the same sample data as the local-file example and prints `Laser Controller`. Stop the server with `Ctrl+C` when finished.

## Input format and status rules

The JSON input must contain an array of device objects. Each object must include `id`, `name`, `temperature`, and `online`.

```json
[
  {
    "id": 101,
    "name": "Laser Controller",
    "temperature": 42.5,
    "online": true
  }
]
```

| Condition | Status |
| --- | --- |
| The device is offline | `OFFLINE` |
| The device is online and its temperature is above 70 °C | `WARNING` |
| The device is online and its temperature is 70 °C or lower | `OK` |

The CLI reports missing files, HTTP errors, connection errors, invalid JSON, and invalid device structure. An empty array `[]` is valid and produces no matches.

## Run the tests

```powershell
python -m pip install pytest
python -m pytest -v
```

The automated tests cover a matching result, an empty result, an invalid filter status, and a JSON file whose first device is valid and whose second device is invalid.

## Project files

| File | Purpose |
| --- | --- |
| `device_cli.py` | Parses command-line arguments, selects the data source, and prints results or errors. |
| `device_monitor.py` | Loads local JSON, validates device structure, evaluates status, and filters devices. |
| `api_demo.py` | Loads device data from an HTTP endpoint and provides a standalone demo. |
| `devices.json` | Sample device data for the CLI examples. |
| `test_device_status.py` | Automated tests for filtering and JSON validation. |