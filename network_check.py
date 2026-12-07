import socket
import time
from typing import Optional

def check_local_services(host: str = "127.0.0.1", ports: Optional[list[int]] = None, timeout: float = 1.0) -> None:
    """Local TCP Port Diagnostic Utility: Checks listening ports and TCP handshake latency."""
    if ports is None:
        ports = [22, 80, 443, 3389, 8080]

    print("=" * 62)
    print("  LOCAL TCP PORT & HANDSHAKE LATENCY DIAGNOSTIC UTILITY")
    print(f"  Target Host: {host} | Timeout: {timeout}s")
    print("=" * 62)

    open_count = 0

    for port in ports:
        start_time = time.perf_counter()
        try:
            with socket.create_connection((host, port), timeout=timeout):
                latency = (time.perf_counter() - start_time) * 1000
                print(f"[OPEN]   Port {port:<5} | TCP handshake: {latency:>6.2f} ms")
                open_count += 1
        except socket.gaierror:
            print(f"[ERROR]  Unable to resolve target hostname: {host}")
            return
        except (socket.timeout, ConnectionRefusedError):
            print(f"[CLOSED] Port {port:<5} | Connection timed out or refused")
        except OSError as err:
            print(f"[ERROR]  Port {port:<5} | Socket error: {err.strerror}")

    print("-" * 62)
    print(f"Summary: {open_count}/{len(ports)} tested ports accepted a TCP connection on {host}.")
    print("=" * 62)

if __name__ == "__main__":
    check_local_services()
