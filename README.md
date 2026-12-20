# PortPeek

A lightweight, multithreaded TCP port scanner written in Python. PortPeek helps you audit which ports are open on machines and networks you own or are authorized to test.

> **Legal notice:** Only scan systems you own or have explicit written permission to test. Unauthorized scanning may be illegal in your jurisdiction. The authors accept no responsibility for misuse.

## Features

- Fast parallel scanning with a configurable thread pool
- Single ports, lists, and ranges (`22,80,443` or `1-1024`)
- Hostname resolution and common service-name lookup
- Optional banner grabbing (`--banner`)
- Save results to a text file (`-o`)
- Pure standard library, no dependencies

## Requirements

- Python 3.9 or newer
- Git (optional, for cloning)

## Installation

### Linux / macOS

```bash
git clone https://github.com/<your-username>/portpeek.git
cd portpeek
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Or run everything in one go: `bash install.sh`

### Windows (PowerShell)

```powershell
git clone https://github.com/<your-username>/portpeek.git
cd portpeek
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```bash
python port_scanner.py <host> [options]
```

| Option | Description | Default |
|---|---|---|
| `-p, --ports` | Ports to scan, e.g. `80,443` or `1-1024` | `1-1024` |
| `-t, --threads` | Number of worker threads | `100` |
| `--timeout` | Per-port timeout in seconds | `0.5` |
| `--banner` | Try to grab service banners | off |
| `-o, --output` | Save results to a file | none |

### Examples

```bash
# Scan your own machine
python port_scanner.py 127.0.0.1

# Scan a custom range with banner grabbing
python port_scanner.py 192.168.1.10 -p 1-1024 --banner

# Full scan, 200 threads, save results
python port_scanner.py 192.168.1.10 -p 1-65535 -t 200 -o results.txt
```

### Sample output

```
Scanning 192.168.1.10 (192.168.1.10) - 1024 ports, 100 threads
  22/tcp open  ssh  | SSH-2.0-OpenSSH_9.6
  80/tcp open  http

Done in 2.31s - 2 open port(s) found.
```

## Roadmap

- UDP scanning
- CIDR / subnet scanning
- JSON and CSV output
- Protocol-specific service detection

## Contributing

Pull requests are welcome. Please open an issue first to discuss larger changes.

## License

Released under the [MIT License](LICENSE).
