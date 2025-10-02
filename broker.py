
"""Minimal local MQTT broker using amqtt."""
import asyncio
import signal
import sys
import warnings
from pathlib import Path

import yaml
from amqtt.broker import Broker

# Suppress specific deprecation warnings from amqtt
warnings.filterwarnings("ignore", category=DeprecationWarning, module="amqtt")


async def _run(config_path: Path) -> None:
    with config_path.open("r", encoding="utf-8") as fh:
        config = yaml.safe_load(fh)
    
    # Initialize broker with updated configuration
    broker = Broker(config)
    await broker.start()
    
    # Print startup message
    listeners = config.get("listeners", {})
    for name, listener_config in listeners.items():
        bind_address = listener_config.get("bind", "unknown")
        print(f"MQTT Broker started - Listening on {bind_address}")

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, stop_event.set)
        except NotImplementedError:
            # Windows compatibility
            pass

    print("Press Ctrl+C to stop the broker")
    await stop_event.wait()
    print("Shutting down broker...")
    await broker.shutdown()
    print("Broker stopped")


def main() -> None:
    config_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("broker.yml")
    asyncio.run(_run(config_path))


if __name__ == "__main__":
    main()
