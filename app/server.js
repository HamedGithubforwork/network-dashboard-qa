const express = require("express");
const cors = require("cors");
const path = require("path");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

let devices = [
  { id: 1, name: "Router-01", ip: "192.168.1.1", type: "Router", status: "Online" },
  { id: 2, name: "Switch-01", ip: "192.168.1.2", type: "Switch", status: "Offline" },
  { id: 3, name: "Firewall-01", ip: "192.168.1.3", type: "Firewall", status: "Online" }
];

app.get("/api/devices", (req, res) => {
  res.json(devices);
});

app.get("/api/devices/:id", (req, res) => {
  const device = devices.find((d) => d.id === Number(req.params.id));

  if (!device) {
    return res.status(404).json({ error: "Device not found" });
  }

  res.json(device);
});

app.post("/api/devices", (req, res) => {
  const { name, ip, type, status } = req.body;

  if (!name || !ip || !type || !status) {
    return res.status(400).json({ error: "All fields are required" });
  }

  const newDevice = {
    id: devices.length + 1,
    name,
    ip,
    type,
    status
  };

  devices.push(newDevice);
  res.status(201).json(newDevice);
});

app.listen(PORT, () => {
  console.log(`Network dashboard running at http://localhost:${PORT}`);
});