# Python Local MQTT Broker

A minimal, production-leaning MQTT broker you can run locally using Python and `amqtt` (asyncio-based). It binds to `127.0.0.1:1883` by default and allows anonymous connections for development.

## Quickstart

### 1) Prerequisites

- Python 3.10+
- macOS, Linux, or Windows

### 2) Setup

```bash
cd python-local-mqtt-broker
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3) Run the broker

```bash
python broker.py
```

The broker loads `broker.yml` by default. To specify a custom config path:

```bash
python broker.py path/to/your.yml
```

You should see output like:

```
MQTT Broker started - Listening on 127.0.0.1:1883
Press Ctrl+C to stop the broker
```

## Configuration

The default config is in `broker.yml`:

```yaml
# amqtt broker configuration for local development
listeners:
  default:
    type: tcp
    bind: 127.0.0.1:1883
```

**Notes**

- `bind` is set to loopback (`127.0.0.1`) to keep the broker local. Change it to `0.0.0.0` only if you understand the implications.
- Anonymous connections are allowed by default for development convenience.
- The configuration has been simplified to avoid deprecated warnings from the amqtt library.

## Features

- **Clean startup**: No deprecation warnings or configuration errors
- **Anonymous access**: Enabled by default for easy local development
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Graceful shutdown**: Proper cleanup when stopped with Ctrl+C

## Smoke test

Use any MQTT client to verify publish/subscribe. Examples:

**Python (paho-mqtt)**

```bash
pip install paho-mqtt
```

```python
import time
import threading
from paho.mqtt import client as mqtt

topic = "demo/hello"

def sub():
    c = mqtt.Client()
    c.connect("127.0.0.1", 1883, 60)
    c.subscribe(topic, qos=0)
    c.on_message = lambda _c, _u, m: print("received:", m.topic, m.payload.decode())
    c.loop_forever()

threading.Thread(target=sub, daemon=True).start()

pub = mqtt.Client()
pub.connect("127.0.0.1", 1883, 60)
for i in range(3):
    pub.publish(topic, f"hello #{i}")
    time.sleep(0.5)
pub.disconnect()
time.sleep(1)
```

**mosquitto clients (if installed)**

```bash
mosquitto_sub -h 127.0.0.1 -p 1883 -t "demo/#"
mosquitto_pub -h 127.0.0.1 -p 1883 -t "demo/hello" -m "hi"
```

## Hardening (beyond local)

- **Authentication**: For production use, you can add authentication plugins to the configuration.
- **Bind to a specific interface** or protect with a firewall.
- **TLS** termination if exposing beyond localhost.
- **Resource limits** (file descriptors, connection caps).
- **Monitoring**: Consider adding logging and monitoring for production deployments.

## Troubleshooting

- **Port conflicts**: Ensure nothing else is listening on `1883`.
- **Firewall/AV blocks**: Allow local TCP connections on `127.0.0.1:1883`.
- **Windows CTRL+C handling**: The broker should shutdown gracefully with Ctrl+C.
- **Deprecation warnings**: The current configuration avoids deprecated amqtt settings.

## Recent Changes

This broker configuration has been updated to:

- Remove deprecated `auth`, `topic-check`, and `sys_interval` configuration options
- Suppress deprecation warnings from the amqtt library
- Provide clear startup and shutdown messages
- Use a minimal, stable configuration that works reliably

## License

MIT
