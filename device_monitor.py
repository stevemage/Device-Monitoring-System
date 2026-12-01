import json
ALLOWED_STATUSES = ("OK", "WARNING", "OFFLINE")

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
        "online": True
    },
    {
        "id": 103,
        "name": "Vacuum Pump",
        "temperature": 35.0,
        "online": False
    },
    {
        "id": 104,
        "name": "Power Supply",
        "temperature": 65.0,
        "online": True
    }
]

#devices = []

# devices = [
#     {
#         "id": 101,
#         "name": "Laser Controller",
#         "temperature": 42.5,
#         "online": True
#     },
#     {
#         "id": 102,
#         "name": "Cooling Unit",
#         "temperature": 30.2,
#         "online": True
#     },
#     {
#         "id": 103,
#         "name": "Vacuum Pump",
#         "temperature": 35.0,
#         "online": True
#     }
# ]

# devices = [
#     {
#         "id": 101,
#         "name": "Laser Controller",
#         "temperature": 42.5,
#         "online": False
#     },
#     {
#         "id": 102,
#         "name": "Cooling Unit",
#         "temperature": 30.2,
#         "online": False
#     }
# ]

# devices = [
#     {
#         "id": 101,
#         "name": "Laser Controller",
#         "temperature": 72.5,
#         "online": False
#     }
# ]


def evaluate_device_status(device):
    """Evaluate the status of a device based on its temperature and online status."""
    if not device["online"]:
        return "OFFLINE"
    elif device["temperature"] > 70:
        return "WARNING"
    else:
        return "OK"

def get_devices():
    """Return all monitored devices."""
    return devices


def print_devices():
    """Print basic information about devices."""
    for device in get_devices():
        status = evaluate_device_status(device)
        print(f"{device['id']}: {device['name']} - {status}")
    print(get_status_summary())

def get_status_summary():
    """Return stats for all devices statuses."""
    
    summary = {
        "OK": 0,
        "WARNING": 0,
        "OFFLINE": 0
    }

    for device in get_devices():
        status = evaluate_device_status(device)
        summary[status] += 1

    return summary


def filter_devices_by_status(target_status):
    """Return devices matching the specified status,
    or raise ValueError if the status is invalid."""
    
    devices = get_devices()
    return filter_device_list_by_status(devices, target_status)


def filter_device_list_by_status(devices, target_status):
    """Return devices matching the specified status,
    or raise ValueError if the status is invalid.
    Input devices list is input argument for
    the function."""

    if target_status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid device status: {target_status}")
    
    result = []
    for device in devices:
        status = evaluate_device_status(device)
        if status == target_status:
            result.append(device)

    return result
    


def print_filtered_devices(target_status):
    """Print basic information about devices matching
    the specified status."""

    try:
        filtered_devices = filter_devices_by_status(target_status)

    except ValueError as error:
        print(error)
        return

    if filtered_devices == []:
        print("No matching devices found.")
        return

    for device in filtered_devices:
        status = evaluate_device_status(device)
        print(f"{device['id']}: {device['name']} - {status}")


def load_devices_from_json(file_path):   
    with open(file_path, encoding="utf-8") as file:
        file_content = json.load(file)
        validate_devices(file_content)
        return file_content


def validate_devices(devices):
    if not isinstance(devices, list):
        raise ValueError("Expected a list of devices.")

    req_keys = ("id", "name", "temperature", "online")

    for device in devices:
        if not isinstance(device, dict):            
            raise ValueError("Expected each device to be a dictionary.")

        for key in req_keys:
            if key not in device:
                raise ValueError(f"Missing required key: {key}")


if __name__ == "__main__":
    try:
        devices = load_devices_from_json("devices.json")

    except json.JSONDecodeError:
        print("File contains invalid JSON.")
    except ValueError as error:
        print(error)
    except FileNotFoundError:
        print("File not found.")
    else:
        print(len(devices))
        if devices:
            print(devices[0]["name"])
        else:
            print("No devices found.")

    #print_filtered_devices("OK")
    #print(filter_devices_by_status("OK"))
    #print_devices()
