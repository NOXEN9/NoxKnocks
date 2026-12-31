# NoxKnocks 🚪

**1024 doors. Who answers?**

A small TCP port scanner in Python. It knocks on every port, shows the ones that answer, and needs no extra libraries.

![NoxKnocks example output](banner.png)

> ⚠️ Scan only your own machine, labs, or targets you have permission to test.

## Features

- TCP connect scan, using only the Python standard library
- Service names from the system's own list
- `--target` and `--timeout` options
- Live counter that stays on one line
- `Ctrl + C` stops the scan and still shows what it found
- Functions can be imported into other scripts

## Usage

Needs Python 3.6 or newer.

```bash
git clone https://github.com/NOXEN9/NoxKnocks.git
cd NoxKnocks
python noxknocks.py
```

On Windows, use `py noxknocks.py`.

Choose a target and a timeout:

```bash
python noxknocks.py --target 192.168.1.10 --timeout 0.5
```

| Option | What it does | Default |
|---|---|---|
| `--target` | IP or hostname to scan | `127.0.0.1` |
| `--timeout` | Seconds to wait for each port. Use `0.5` or more for machines on the network | `0.1` |
| `--help` | Shows all options | |

To scan other ports, change this line at the top of the file:

```python
ports = range(1, 1025)      # or a list: [22, 80, 443]
```

Or use it in your own script:

```python
from noxknocks import is_open

print(is_open("127.0.0.1", 445))
```

## How it works

1. `connect_ex` tries to open a TCP connection to each port.
2. It returns `0` if the port answered. Any other number means it didn't.
3. For open ports, `getservbyport` looks up the usual service name.

## Limits

- It checks one port at a time, so a full scan can take a couple of minutes.
- The service name is a guess from the port number. It doesn't ask the service itself.
- A short timeout can miss open ports on a slow network.
- TCP only.

## Roadmap

- [x] `--target` and `--timeout` options
- [ ] `--ports` option
- [ ] Banner grabbing: ask the service for its name
- [ ] Fall back to the `nmap-services` list, marked with `?`
- [ ] HTTP probe: read the `Server` header
- [ ] Threading for speed

## About

Built by [NOXEN9](https://github.com/NOXEN9) while learning Python sockets. I wrote the core scanner, with AI assistance for guidance and the terminal UI.

Released under the [MIT License](LICENSE).
