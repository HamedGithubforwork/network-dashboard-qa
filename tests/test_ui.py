import uuid

from playwright.sync_api import expect


BASE_URL = "http://localhost:3000"


def test_login_success(page):
    page.goto(BASE_URL)

    page.fill("#username", "admin")
    page.fill("#password", "password123")
    page.click("button:has-text('Login')")

    page.wait_for_url("**/devices.html")

    assert "devices.html" in page.url
    expect(page.locator("h1")).to_have_text("Network Devices")


def test_login_failure(page):
    page.goto(BASE_URL)

    page.fill("#username", "wronguser")
    page.fill("#password", "wrongpass")
    page.click("button:has-text('Login')")

    expect(page.locator("#message")).to_have_text(
        "Invalid username or password"
    )


def test_device_list_loads(page):
    page.goto(f"{BASE_URL}/devices.html")

    expect(
        page.get_by_text(
            "Router-01 - 192.168.1.1 - Router - Online",
            exact=True
        )
    ).to_be_visible()

    expect(
        page.get_by_text(
            "Switch-01 - 192.168.1.2 - Switch - Offline",
            exact=True
        )
    ).to_be_visible()

    expect(
        page.get_by_text(
            "Firewall-01 - 192.168.1.3 - Firewall - Online",
            exact=True
        )
    ).to_be_visible()


def test_add_device_page_loads(page):
    page.goto(f"{BASE_URL}/add-device.html")

    expect(page.locator("h1")).to_have_text("Add Network Device")


def test_add_device_required_fields_validation(page):
    page.goto(f"{BASE_URL}/add-device.html")

    page.click("button:has-text('Add Device')")

    expect(page.locator("#message")).to_have_text(
        "All fields are required"
    )


def test_add_device_success(page):
    page.goto(f"{BASE_URL}/add-device.html")

    unique_name = f"UITestRouter{uuid.uuid4().hex[:6]}"

    page.fill("#name", unique_name)
    page.fill("#ip", "10.0.0.5")
    page.select_option("#type", "Router")
    page.select_option("#status", "Online")
    page.click("button:has-text('Add Device')")

    expect(page.locator("#message")).to_have_text(
        "Device added successfully"
    )


def test_added_device_appears_in_device_list(page):
    page.goto(f"{BASE_URL}/add-device.html")

    unique_name = f"UITestSwitch{uuid.uuid4().hex[:6]}"

    page.fill("#name", unique_name)
    page.fill("#ip", "10.0.0.6")
    page.select_option("#type", "Switch")
    page.select_option("#status", "Offline")
    page.click("button:has-text('Add Device')")

    expect(page.locator("#message")).to_have_text(
        "Device added successfully"
    )

    page.click("text=Back to Devices")

    expect(page.get_by_text(unique_name)).to_be_visible()