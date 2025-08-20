#!/usr/bin/env python3
"""
Task 03 — Simple TCP Port Scanner (CodeCraft Internship)
Author: Qammar Abbas
Description:
  A fast, lightweight TCP port scanner with optional banner grabbing and CSV output.
  Usage examples:
    python port_scanner.py --host 127.0.0.1 --ports 1-1024
    python port_scanner.py --host scanme.nmap.org --ports 20,21,22,80,443 --banner --csv results.csv
"""
import argparse
import socket
import concurrent.futures
from datetime import datetime
from typing import List, Tuple, Optional

socket.setdefaulttimeout(0.5)

COMMON_PAYLOADS = [
    b"HEAD / HTTP/1.0\r\n\r\n",
    b"\r\n",
]

def parse_ports(ports_str: str) -> List[int]:
    ports: List[int] = []
    for part in ports_str.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-', 1)
            start = int(a)
            end = int(b)
            if start > end:
                start, end = end, start
            ports.extend(range(start, end + 1))
        else:
            ports.append(int(part))
    # Deduplicate and sort
    return sorted(set(p for p in ports if 1 <= p <= 65535))

def try_connect(host: str, port: int, banner: bool=False) -> Tuple[int, bool, Optional[str]]:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            result = s.connect_ex((host, port))
            if result != 0:
                return port, False, None
            grabbed = None
            if banner:
                try:
                    s.settimeout(0.7)
                    for payload in COMMON_PAYLOADS:
                        try:
                            s.sendall(payload)
                        except Exception:
                            pass
                        try:
                            data = s.recv(256)
                            if data:
                                grabbed = data.decode(errors='ignore').strip()
                                break
                        except Exception:
                            continue
                except Exception:
                    pass
            return port, True, grabbed
    except Exception:
        return port, False, None

def scan(host: str, ports: List[int], banner: bool, workers: int) -> List[Tuple[int, str, Optional[str]]]:
    results: List[Tuple[int, str, Optional[str]]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(try_connect, host, p, banner) for p in ports]
        for fut in concurrent.futures.as_completed(futures):
            p, is_open, grabbed = fut.result()
            status = "open" if is_open else "closed"
            results.append((p, status, grabbed))
    results.sort(key=lambda x: x[0])
    return results

def main():
    ap = argparse.ArgumentParser(description="Simple TCP Port Scanner (with optional banner grabbing)")
    ap.add_argument("--host", required=True, help="Target host (IP or domain)")
    ap.add_argument("--ports", default="1-1024", help="Ports to scan, e.g., '1-1024' or '22,80,443' or mix '1-1024,3306'")
    ap.add_argument("--banner", action="store_true", help="Attempt to grab a short banner from open ports")
    ap.add_argument("--workers", type=int, default=200, help="Number of concurrent workers (default: 200)")
    ap.add_argument("--csv", help="Path to save results as CSV")
    args = ap.parse_args()

    host = args.host
    ports = parse_ports(args.ports)
    if not ports:
        print("No valid ports to scan.")
        return

    started = datetime.utcnow()
    print(f"=== Simple TCP Port Scanner ===")
    print(f"Target: {host}")
    print(f"Ports: {ports[0]}..{ports[-1]} ({len(ports)} ports)" if len(ports) > 2 else f"Ports: {ports}")
    print(f"Banner grabbing: {'enabled' if args.banner else 'disabled'}")
    print(f"Workers: {args.workers}")
    print(f"Started (UTC): {started:%Y-%m-%d %H:%M:%S}")
    print("-" * 48)

    results = scan(host, ports, args.banner, args.workers)

    open_ports = [r for r in results if r[1] == 'open']
    for p, status, grabbed in open_ports:
        line = f"{p}/tcp {status}"
        if args.banner and grabbed:
            line += f" | banner: {grabbed[:120].replace('\\n',' ')}"
        print(line)

    print("-" * 48)
    finished = datetime.utcnow()
    duration = (finished - started).total_seconds()
    print(f"Finished (UTC): {finished:%Y-%m-%d %H:%M:%S}")
    print(f"Duration: {duration:.2f}s")
    print(f"Open ports: {len(open_ports)}")

    if args.csv:
        import csv
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["host", "port", "status", "banner", "started_utc", "finished_utc", "duration_seconds"])
            for port, status, grabbed in results:
                w.writerow([host, port, status, grabbed or "", started.isoformat(), finished.isoformat(), f"{duration:.2f}"])
        print(f"CSV saved to {args.csv}")

if __name__ == "__main__":
    main()
