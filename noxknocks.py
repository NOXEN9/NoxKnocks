"""
NoxKnocks: TCP connect port scanner
Author: Nox (NOXEN9)
Scan only your own machine, labs, or targets you have permission to test.
"""
# TODO
# - own list of verified service names, marked with "?"
# - HTTP probe: send a small request, read the Server header
# - threading for speed

import argparse
import socket
import time

# ---- Defaults ----
target = "127.0.0.1"
ports = "1-1024"
timeout = 0.1            # use 0.5 or more for machines on the network
# ------------------

RED = "\033[91m"
PURPLE = "\033[38;2;170;90;255m"   # exact RGB, so the terminal theme cannot change it
GRAY = "\033[90m"
RESET = "\033[0m"
CLEAR = "\r\033[K"       # go back to the start of the line and wipe it

BANNER = r"""
 _   _  _____  __
| \ | |/ _ \ \/ /
|  \| | | | \  /
| |\  | |_| /  \
|_| \_|\___/_/\_\   NoxKnocks  //  1024 doors. who answers?
"""


def is_open(target, port):
    s = socket.socket()
    s.settimeout(timeout)
    result = s.connect_ex((target, port))
    s.close()
    return result == 0


def service_name(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def grab_banner(ip, port):
    s = socket.socket()
    s.settimeout(1)
    
    result = s.connect_ex((ip, port))
    try:
        return repr(s.recv(1024).decode(errors="replace").strip())
    except OSError:
        return "No answer"
    finally:
        s.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NoxKnocks: TCP port scanner")
    parser.add_argument("--target", default=target, help="IP or hostname to scan (default: %(default)s)")
    parser.add_argument("--timeout", type=float, default=timeout,
                        help="seconds to wait for each port (default: %(default)s)")
    parser.add_argument("--ports", default=ports,
                        help="Specific port or range to scan (default: %(default)s)")
    parser.add_argument("--banner", action="store_true",
                        help="listen to each open port to see which service answers")
    args = parser.parse_args()
    target = args.target
    timeout = args.timeout
    banner = args.banner
    try:
        if "-" in args.ports:
            start_port, end_port = args.ports.split("-")
        else:
            start_port = args.ports
            end_port = args.ports
        ports = range(int(start_port), int(end_port) + 1)
    except ValueError:
        parser.error("--ports must be a number or a range, like 80 or 1-1024")
    if not ports or ports[0] < 1 or ports[-1] > 65535:
        parser.error("--ports must be between 1 and 65535, smallest first")
    if timeout <= 0:
        parser.error("--timeout must be more than 0")
    try:
        socket.gethostbyname(target)
    except OSError:
        parser.error(f"cannot find the target: {target}")

    print(PURPLE + BANNER + RESET)
    print(f"Target: {target}")
    print(f"Ports : {ports[0]}-{ports[-1]} ({len(ports)} total)\n")

    start = time.time()
    nox = []
    try:
        for port in ports:
            print(f"{CLEAR}{GRAY}Scanning {port}...{RESET}", end="", flush=True)
            if is_open(target, port):
                nox.append(port)
                answer = ""
                if banner:
                    answer = grab_banner(target, port)
                print(f"{CLEAR}{PURPLE}[+] {port:<5} OPEN  {service_name(port)} {answer} {RESET}")
    except KeyboardInterrupt:
        print(f"{CLEAR}{RED}[!] Stopped by user{RESET}")

    seconds = round(time.time() - start, 1)
    color = PURPLE if nox else RED
    print(f"{CLEAR}\n{color}Found {len(nox)} open ports in {seconds}s{RESET}")
    print(nox)
