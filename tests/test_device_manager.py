from iot.device_manager import DeviceManager


def main():
    manager = DeviceManager()

    print("Available devices:")
    print(manager.list_devices())
    print()

    print("Testing MOTOR_07:")
    reading = manager.get_device_status("MOTOR_07")

    assert reading is not None
    assert reading["device_id"] == "MOTOR_07"

    print(reading)
    print()

    print("Testing history:")
    history = manager.get_sensor_history("MOTOR_07")

    assert len(history) == 1

    print(history)
    print()

    print("Advancing simulation...")
    manager.advance_time()

    reading = manager.get_device_status("MOTOR_07")

    assert reading is not None

    print(reading)
    print()

    print("History:")
    history = manager.get_sensor_history("MOTOR_07")

    assert len(history) == 2

    for item in history:
        print(
            f"{item['timestamp']} | "
            f"{item['temperature_c']} °C | "
            f"{item['vibration_mm_s']} mm/s"
        )

    print()
    print("All DeviceManager tests passed!")


if __name__ == "__main__":
    main()
