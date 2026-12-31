# NoxKnock 🚪

**1024 doors. Who answers?**

A small TCP port scanner in Python. It knocks on every port, shows the ones that answer, and needs no extra libraries.

![NoxKnock example output](banner.png)

> ⚠️ Scan only your own machine, labs, or targets you have permission to test.

## Features

- TCP connect scan, using only the Python standard library
- Service names from the system's own list
- Live counter that stays on one line
- `Ctrl + C` stops the scan and still shows what it found
- Functions can be imported into other scripts

## Usage

Needs Python 3.6 or newer.

```bash
git clone https://github.com/NOXEN9/NoxKnock.git
cd NoxKnock
python noxknock.py
```

On Windows, use `py noxknock.py`.

Change the settings at the top of the file:

```python
target = "127.0.0.1"
ports = range(1, 1025)      # or a list: [22, 80, 443]
timeout = 0.1               # use 0.5 or more for machines on the network
```

Or use it in your own script:

```python
from noxknock import is_open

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

- [ ] Banner grabbing: ask the service for its name
- [ ] Fall back to the `nmap-services` list, marked with `?`
- [ ] HTTP probe: read the `Server` header
- [ ] Threading for speed

## About

Built by [NOXEN9](https://github.com/NOXEN9) while learning Python sockets. I wrote the core scanner, with AI assistance for guidance and the terminal UI.

Released under the [MIT License](LICENSE).
