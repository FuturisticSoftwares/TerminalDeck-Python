#!/usr/bin/env python3
"""
FuturisticSoftwares // TerminalDeck-Python CLI
Official Repo: https://github.com/FuturisticSoftwares/TerminalDeck-Python
"""

from __future__ import annotations

import datetime
import json
import os
import platform
import socket
import sys


def collect_sysinfo() -> dict:
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except OSError:
        local_ip = "127.0.0.1"

    return {
        "product": "TerminalDeck-Python",
        "repo": "https://github.com/FuturisticSoftwares/TerminalDeck-Python",
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "hostname": hostname,
        "local_ip": local_ip,
        "os": platform.system(),
        "os_release": platform.release(),
        "machine": platform.machine(),
        "python_version": platform.python_version(),
        "cpu_count": os.cpu_count() or 1,
        "cwd": os.getcwd(),
    }


def main(argv: list[str]) -> int:
    cmd = (argv[1] if len(argv) > 1 else "sysinfo").lower()
    info = collect_sysinfo()

    if cmd == "json":
        print(json.dumps(info, indent=2))
        return 0
    if cmd == "net":
        print(f"HOST : {info['hostname']}")
        print(f"IPv4 : {info['local_ip']}")
        return 0

    print("============================================================")
    print("  FUTURISTIC SOFTWARES // TERMINALDECK-PYTHON CLI v1.0.0")
    print("============================================================")
    print(f"  HOST   : {info['hostname']} ({info['local_ip']})")
    print(f"  SYSTEM : {info['os']} {info['os_release']} [{info['machine']}]")
    print(f"  PYTHON : {info['python_version']} • CPUs: {info['cpu_count']}")
    print(f"  CWD    : {info['cwd']}")
    print("============================================================")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
