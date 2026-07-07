# VortexTech Cyber Security Internship — Week 2

## What this is
Week 2 task for the VortexTech Cyber Security Internship Track: hands-on practice with two foundational security tools — a **password strength checker** (written in Python) and a **basic port scan** using Nmap, run only against my own machine/network.

## What's in this repo
- `password_checker.py` — a Python script that evaluates password strength (length, character variety, and a common-password check) and gives a Weak/Medium/Strong rating with feedback.
- `Week2-Writeup.md` — full write-up: password checker logic + example outputs, port scan results and what they mean, and a reflection on real-world security risk.
- `README.md` — this file.

## How to run

### Password checker
Requires Python 3 (no extra libraries needed).
```bash
python3 password_checker.py
```
Type any password when prompted to see its strength rating and feedback. Type `quit` to exit.

### Port scan
This part was run using [Nmap](https://nmap.org/) (free tool, download from nmap.org):
```bash
nmap localhost
```
⚠️ **Only scan devices/networks you own or have explicit permission to test.** No third-party network was scanned for this task — only localhost / my own home network.

## Notes
Full scan results, screenshots/notes, and the reflection on password + port security risks are documented in `Week2-Writeup.md`.
