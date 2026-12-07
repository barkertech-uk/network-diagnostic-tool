# Local TCP Port & Handshake Latency Diagnostic Utility

A lightweight command-line diagnostic script built with Python's standard library to test local TCP port reachability and measure initial connection handshake latency.

## Features
- **Zero External Dependencies:** Uses only built-in Python modules (`socket`, `time`, `typing`).
- **High-Precision Timing:** Measures TCP connection handshake times in milliseconds using `time.perf_counter()`.
- **Granular Error Handling:** Separates DNS resolution failures (`socket.gaierror`) from connection timeouts, refused connections, and OS-level socket errors.
- **Clean CLI Reporting:** Outputs structured status rows and a final connection summary.

## Requirements
- Python 3.9 or newer
- Windows, Linux, or macOS terminal

## Installation & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/barkertech-uk/network-diagnostic-tool.git
   cd network-diagnostic-tool
   ```
2. Run the diagnostic script:
   ```bash
   python network_check.py
   ```

## Example Output
```text
==============================================================
  LOCAL TCP PORT & HANDSHAKE LATENCY DIAGNOSTIC UTILITY
  Target Host: 127.0.0.1 | Timeout: 1.0s
==============================================================
[CLOSED] Port 22    | Connection timed out or refused
[OPEN]   Port 80    | TCP handshake:   0.42 ms
[CLOSED] Port 443   | Connection timed out or refused
[CLOSED] Port 3389  | Connection timed out or refused
[CLOSED] Port 8080  | Connection timed out or refused
--------------------------------------------------------------
Summary: 1/5 tested ports accepted a TCP connection on 127.0.0.1.
==============================================================
```

## Scope & Limitations
- **Localhost Default:** Defaults to `127.0.0.1` to safely demonstrate socket diagnostics without scanning external networks.
- **Transport-Layer Check Only:** An `[OPEN]` status confirms that a TCP handshake succeeded. It does not verify application-layer health or protocol authentication.
