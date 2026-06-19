import requests

BASE_URL = "http://localhost:3000"


def test_get_devices_returns_200():
    response = requests.get(f"{BASE_URL}/api/devices")

    assert response.status_code == 200


def test_get_devices_returns_list():
    response = requests.get(f"{BASE_URL}/api/devices")
    devices = response.json()

    assert isinstance(devices, list)
    assert len(devices) >= 3


def test_device_has_expected_fields():
    response = requests.get(f"{BASE_URL}/api/devices")
    devices = response.json()

    first_device = devices[0]

    assert "id" in first_device
    assert "name" in first_device
    assert "ip" in first_device
    assert "type" in first_device
    assert "status" in first_device


def test_get_single_device():
    response = requests.get(f"{BASE_URL}/api/devices/1")
    device = response.json()

    assert response.status_code == 200
    assert device["name"] == "Router-01"
    assert device["type"] == "Router"


def test_invalid_device_returns_404():
    response = requests.get(f"{BASE_URL}/api/devices/999")

    assert response.status_code == 404
    assert response.json()["error"] == "Device not found"


def test_create_device():
    new_device = {
        "name": "Test-Router",
        "ip": "10.0.0.1",
        "type": "Router",
        "status": "Online"
    }

    response = requests.post(f"{BASE_URL}/api/devices", json=new_device)
    created_device = response.json()

    assert response.status_code == 201
    assert created_device["name"] == "Test-Router"
    assert created_device["ip"] == "10.0.0.1"
    assert created_device["type"] == "Router"
    assert created_device["status"] == "Online"


def test_create_device_missing_fields_returns_400():
    incomplete_device = {
        "name": "Broken-Device"
    }

    response = requests.post(f"{BASE_URL}/api/devices", json=incomplete_device)

    assert response.status_code == 400
    assert response.json()["error"] == "All fields are required"