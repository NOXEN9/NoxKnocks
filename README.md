# NoxKnocks 🚪

**1024 doors. Who answers?**

A small TCP port scanner in Python. It knocks on every port, shows the ones that answer, and needs no extra libraries.

![NoxKnocks example output](banner.png)

> ⚠️ Scan only your own machine, labs, or targets you have permission to test.

## Features

- TCP connect scan, using only the Python standard library
- Service names from the system's own list
- Banner grabbing with `--banner`: asks each open port what it is running
- `--target`, `--ports` and `--timeout` options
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

Choose a target, ports and a timeout:

```bash
python noxknocks.py --target 192.168.1.10 --ports 1-1024 --timeout 0.5
python noxknocks.py --ports 445
```

Ask open ports what they are running:

```bash
python noxknocks.py --ports 22 --banner
```

```
[+] 22    OPEN  ssh 'SSH-2.0-OpenSSH_9.6'
```

| Option | What it does | Default |
|---|---|---|
| `--target` | IP or hostname to scan | `127.0.0.1` |
| `--ports` | One port (`445`) or a range (`130-140`) | `1-1024` |
| `--timeout` | Seconds to wait for each port. Use `0.5` or more for machines on the network | `0.1` |
| `--banner` | Listens to each open port and shows what it says | off |
| `--help` | Shows all options | |

Or use it in your own script:

```python
from noxknocks import is_open

print(is_open("127.0.0.1", 445))
```

## How it works

1. `connect_ex` tries to open a TCP connection to each port.
2. It returns `0` if the port answered. Any other number means it didn't.
3. For open ports, `getservbyport` looks up the usual service name.
4. With `--banner`, it connects again, waits up to one second, and shows what the service says. The text is printed with `repr`, so hidden terminal codes can't run.

## Limits

- It checks one port at a time, so a full scan can take a couple of minutes.
- The service name is a guess from the port number. Use `--banner` to hear from the service itself.
- `--banner` only hears services that talk first, like SSH, FTP and SMTP. HTTP stays quiet, so it shows `No answer`.
- A short timeout can miss open ports on a slow network.
- TCP only.

## Roadmap

- [x] `--target` and `--timeout` options
- [x] `--ports` option
- [x] `--banner` option: read what the service says
- [ ] Own list of verified service names, marked with `?`
- [ ] HTTP probe: read the `Server` header
- [ ] Threading for speed

## About

Built by [NOXEN9](https://github.com/NOXEN9) while learning Python sockets. I wrote the core scanner, with AI assistance for guidance and the terminal UI.

Released under the [MIT License](LICENSE).
