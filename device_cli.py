import argparse
import json
import sys
from device_monitor import load_devices_from_json
from device_monitor import filter_device_list_by_status
from device_monitor import ALLOWED_STATUSES
from api_demo import load_devices_from_url
from urllib.error import HTTPError, URLError

def main(argv=None):
    parser = argparse.ArgumentParser(description="Filter devices by status.")
    parser.add_argument("source", help="Path or URL to the JSON data")
    parser.add_argument("status", choices=ALLOWED_STATUSES)
    parser.add_argument("--count", action="store_true", help="Print only the number of matching devices.")
    parser.add_argument("--ids", action="store_true", help="Print only IDs of matching devices.")
    # args = parser.parse_args()
    args = parser.parse_args(argv)

    if args.count and args.ids:
        print("Cannot use both switches --count and --ids.", file=sys.stderr)
        return 2

    try:
        if args.source.startswith(("http://", "https://")):
            _, devices = load_devices_from_url(args.source)
        else:
            devices = load_devices_from_json(args.source)

    except HTTPError as error:
        print(f"HTTP error {error.code}: {error.reason}")
    except URLError as error:
        print(f"Connection error: {error.reason}")
    except FileNotFoundError:
        print("File not found.", file=sys.stderr)
        # raise SystemExit(1)
        return 1
    except json.JSONDecodeError:
        print("Source contains invalid JSON.", file=sys.stderr)
        # raise SystemExit(1)
        return 1
    except ValueError as error:
        print(error, file=sys.stderr)
        # raise SystemExit(1)
        return 1

    else:
        matches = filter_device_list_by_status(devices, args.status)

        if args.count:
            print(len(matches))
        elif args.ids:
            if not matches:
                print("No matching devices found.")
            for device in matches:
                print(device["id"])
        elif matches:
            for device in matches:
                print(device["name"])
        else:
            print("No matching devices found.")

        return 0

if __name__ == "__main__":
    raise(SystemExit(main()))

