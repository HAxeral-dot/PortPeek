#!/usr/bin/env python3
"""
Simple multithreaded TCP port scanner.

Only scan hosts you own or have explicit written permission to test.

Examples:
    python port_scanner.py 127.0.0.1
    python port_scanner.py 192.168.1.10 -p 1-1024
    python port_scanner.py scanme.nmap.org -p 22,80,443 --banner
    python port_scanner.py 192.168.1.10 -p 1-65535 -t 200 -o results.txt
"""

import argparse
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def parse_ports(spec: str) -> list[int]:
    """Turn '22,80,1000-1010' into a sorted list of unique ports."""
    ports = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start, end = part.split("-", 1)
            start, end = int(start), int(end)
            if start > end:
                raise ValueError(f"Invalid range: {part}")
            ports.update(range(start, end + 1))
        else:
            ports.add(int(part))
    if not ports or min(ports) < 1 or max(ports) > 65535:
        raise ValueError("Ports must be between 1 and 65535")
    return sorted(ports)


def grab_banner(sock: socket.socket) -> str:
    """Try to read a short banner from an open socket."""
    try:
        sock.settimeout(1.0)
        data = sock.recv(128)
        return data.decode(errors="replace").strip().replace("\n", " ")
    except (socket.timeout, OSError):
        return ""


def scan_port(host: str, port: int, timeout: float, banner: bool):
    """Return (port, service, banner) if open, otherwise None."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            if sock.connect_ex((host, port)) == 0:
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    service = "unknown"
                info = grab_banner(sock) if banner else ""
                return port, service, info
    except OSError:
        pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Simple TCP port scanner")
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument("-p", "--ports", default="1-1024",
                        help="Ports, e.g. 80,443 or 1-1024 (default: 1-1024)")
    parser.add_argument("-t", "--threads", type=int, default=100,
                        help="Number of threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=0.5,
                        help="Per-port timeout in seconds (default: 0.5)")
    parser.add_argument("--banner", action="store_true",
                        help="Try to grab service banners")
    parser.add_argument("-o", "--output", help="Save results to a file")
    args = parser.parse_args()

    try:
        ports = parse_ports(args.ports)
    except ValueError as e:
        print(f"Error: {e}")
        return 1

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        print(f"Error: could not resolve {args.host}")
        return 1

    print(f"Scanning {args.host} ({ip}) - {len(ports)} ports, {args.threads} threads")
    start = time.time()
    results = []

    try:
        with ThreadPoolExecutor(max_workers=args.threads) as pool:
            futures = [pool.submit(scan_port, ip, p, args.timeout, args.banner)
                       for p in ports]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    results.append(result)
                    port, service, info = result
                    line = f"  {port}/tcp open  {service}"
                    print(line + (f"  | {info}" if info else ""))
    except KeyboardInterrupt:
        print("\nScan interrupted.")

    results.sort()
    elapsed = time.time() - start
    print(f"\nDone in {elapsed:.2f}s - {len(results)} open port(s) found.")

    if args.output:
        with open(args.output, "w") as f:
            f.write(f"Scan of {args.host} ({ip})\n")
            for port, service, info in results:
                f.write(f"{port}/tcp open {service} {info}\n".rstrip() + "\n")
        print(f"Results saved to {args.output}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
