import json
import random
from datetime import datetime, timedelta
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DEVICES_FILE = BASE_DIR / "iot" / "devices.json"


class DeviceManager:
    """Manage simulated IoT devices and their sensor history."""

    def __init__(self):
        self.devices = self._load_devices()
        self.history = {device_id: [] for device_id in self.devices}
        self.step = 0
        self.simulation_time = datetime.now()

    def _load_devices(self):
        """Load device configuration from JSON."""
        with open(DEVICES_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    def list_devices(self):
        """Return a list of available device IDs."""
        return list(self.devices.keys())

    def get_device(self, device_id):
        """Return device configuration or None if it does not exist."""
        return self.devices.get(device_id)

    def _generate_reading(self, device):
        """Generate a time-evolving sensor reading."""

        device_id = device["device_id"]

        base_temperature = device["temperature_c"]
        base_vibration = device["vibration_mm_s"]
        base_battery = device["battery_percent"]
        base_rssi = device["rssi_dbm"]

        if device_id == "MOTOR_01":
            temperature = base_temperature + random.uniform(-1.0, 1.0)
            vibration = base_vibration + random.uniform(-0.2, 0.2)

        elif device_id == "MOTOR_02":
            temperature = base_temperature + random.uniform(-1.5, 1.5)
            vibration = base_vibration + random.uniform(-0.4, 0.4)

        elif device_id == "MOTOR_07":
            temperature = (
                base_temperature
                + (self.step * 0.8)
                + random.uniform(-1.0, 1.0)
            )

            vibration = (
                base_vibration
                + (self.step * 0.15)
                + random.uniform(-0.25, 0.25)
            )

        elif device_id == "PUMP_03":
            temperature = base_temperature + random.uniform(-2.0, 2.0)
            vibration = base_vibration + random.uniform(-0.8, 0.8)

        elif device_id == "HVAC_01":
            temperature = base_temperature + random.uniform(-0.5, 0.5)
            vibration = base_vibration + random.uniform(-0.1, 0.1)

        else:
            temperature = base_temperature + random.uniform(-1.0, 1.0)
            vibration = base_vibration + random.uniform(-0.3, 0.3)

        battery = (
            base_battery
            - (self.step * 0.05)
            + random.uniform(-0.2, 0.2)
        )

        rssi = base_rssi + random.uniform(-3, 3)

        return {
            "device_id": device_id,
            "device_type": device["device_type"],
            "location": device["location"],
            "temperature_c": round(max(0, temperature), 1),
            "vibration_mm_s": round(max(0, vibration), 1),
            "battery_percent": round(
                max(0, min(100, battery)), 1
            ),
            "rssi_dbm": round(rssi),
            "status": device["status"],
            "timestamp": self.simulation_time.strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
        }

    def get_device_status(self, device_id):
        """
        Generate and return the current reading for a device.

        Returns None if the device does not exist.
        """

        device_id = device_id.upper()

        if device_id not in self.devices:
            return None

        reading = self._generate_reading(self.devices[device_id])

        self.history[device_id].append(reading)

        return reading

    def get_all_status(self):
        """Generate readings for all devices."""
        readings = {}

        for device_id in self.devices:
            readings[device_id] = self.get_device_status(device_id)

        return readings

    def get_sensor_history(self, device_id, limit=5):
        """Return the most recent readings for a device."""

        device_id = device_id.upper()

        if device_id not in self.devices:
            return None

        return self.history[device_id][-limit:]

    def advance_time(self):
        """Advance the simulation by one time step."""
        self.step += 1
        self.simulation_time += timedelta(seconds=30)
        return self.step
