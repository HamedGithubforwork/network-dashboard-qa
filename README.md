# Network Dashboard QA Automation Project

A mock network device dashboard built to practice UI and API test automation for a network automation platform.

This project simulates a small network management dashboard with mock routers, switches, and firewalls. It includes automated UI tests with Playwright and API tests with pytest and Python requests.

## Test Summary

- 14 automated tests total
- 7 REST API tests using pytest and requests
- 7 UI workflow tests using Playwright

## Features

* Login page with valid and invalid login handling
* Network device list page
* Add-device form with validation
* Mock router, switch, and firewall data
* REST API endpoints for network devices
* Automated UI testing with Playwright
* Automated API testing with pytest and requests

## Tech Stack

* JavaScript
* Node.js
* Express
* HTML
* Python
* pytest
* Playwright
* requests
* npm

## Project Structure

```text
network-dashboard-qa/
  app/
    public/
      index.html
      devices.html
      add-device.html
    package.json
    package-lock.json
    server.js
  tests/
    test_api.py
    test_ui.py
  .gitignore
  README.md
```

## How to Run the App

Go into the app folder:

```bash
cd app
```

Install dependencies:

```bash
npm install
```

Start the server:

```bash
npm start
```

Open the app in a browser:

```text
http://localhost:3000
```

Login credentials:

```text
Username: admin
Password: password123
```

## API Endpoints

```text
GET /api/devices
GET /api/devices/:id
POST /api/devices
```

## How to Run the Tests

Keep the server running first:

```bash
cd app
npm start
```

In a second terminal, go to the main project folder and run:

```bash
python -m pytest
```

Expected result:

```text
14 passed
```

## Test Coverage

API tests include:

* Get all devices
* Validate device list response
* Validate expected device fields
* Get a single device
* Handle invalid device ID
* Create a new device
* Validate missing-field errors

UI tests include:

* Successful login
* Failed login
* Device list loading
* Add-device page loading
* Required-field validation
* Successful device creation
* Confirming a newly added device appears in the device list

## Purpose

This project was created to practice QA automation for a network automation dashboard. It is relevant to UI QA, API testing, Python scripting, Playwright automation, pytest, REST API validation, and mock network device testing.
