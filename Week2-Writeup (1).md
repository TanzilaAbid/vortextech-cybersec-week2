# Week 2 — Hands-On with Basic Security Tools

**Track:** Cyber Security Internship — VortexTech
**Week:** 2 of 4

---

## Part 1: Password Strength Checker

### What it does
`password_checker.py` is a Python script that evaluates a password's strength based on:
- **Length** — at least 8 characters (12+ gives a bonus)
- **Character variety** — uppercase, lowercase, digits, special characters
- **Common password check** — instantly flags the password as "Weak" if it matches a list of extremely common passwords (e.g. `123456`, `password`, `qwerty`), regardless of how it scores on other checks

Based on how many checks pass, it prints a rating of **Weak**, **Medium**, or **Strong**, along with specific feedback on what to improve.

### How to run it
```bash
python3 password_checker.py
```
It will prompt you to type passwords one at a time (type `quit` to exit).

### Example test outputs

| Password              | Rating | Feedback |
|-----------------------|--------|----------|
| `123456`              | Weak   | Common password — guessed almost instantly |
| `password`            | Weak   | Common password — guessed almost instantly |
| `qwerty`               | Weak   | Common password — guessed almost instantly |
| `hello`                | Weak   | Too short, no uppercase, no number, no special character |
| `Abcdefg1`             | Medium | Missing a special character |
| `Tr0ub4dor`            | Medium | Missing a special character |
| `Str0ng!Pass2024`      | Strong | No obvious weaknesses found |
| `P@ssw0rd123!`         | Strong | No obvious weaknesses found |

These results make sense: passwords that are short, common, or missing character variety are correctly flagged as weak, while long passwords mixing character types score as strong.

---

## Part 2: Basic Port Scan (Nmap)

### Tool used
[Nmap](https://nmap.org/) — a free, industry-standard network scanning tool. **Only run against localhost/your own home network**, never against a third-party network without permission.

### Command run
```powershell
nmap localhost
```
Run on a Windows machine (Nmap version 7.99).

### Raw scan output
```
Starting Nmap 7.99 ( https://nmap.org )
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00049s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 995 closed tcp ports (reset)
PORT      STATE SERVICE
135/tcp   open  msrpc
445/tcp   open  microsoft-ds
2179/tcp  open  vmrdp
5357/tcp  open  wsdapi
16992/tcp open  amt-soap-http

Nmap done: 1 IP address (1 host up) scanned in 0.55 seconds
```

### Scan results

| Port  | State | Service | What it likely means |
|-------|-------|---------|------------------------|
| 135   | open  | msrpc | Windows RPC (Remote Procedure Call) endpoint mapper — used internally by Windows for inter-process/service communication. Standard on almost every Windows machine. |
| 445   | open  | microsoft-ds | SMB (Server Message Block) — used for Windows file/printer sharing. Historically a common target for worms and ransomware (e.g. WannaCry exploited SMB). |
| 2179  | open  | vmrdp | Related to Hyper-V / Virtual Machine Remote Desktop Protocol — appears because Windows has virtualization features enabled (e.g. Hyper-V, WSL2, or a related virtualization service running). |
| 5357  | open  | wsdapi | Web Services for Devices API — used by Windows for network device discovery (e.g. finding printers/devices on the local network). |
| 16992 | open  | amt-soap-http | Associated with Intel AMT (Active Management Technology), a remote management feature built into some Intel chipsets/motherboards for out-of-band system management. |

**How to read this:** Every port marked "open" means a service on this machine is actively listening for connections. These are all standard Windows/Intel background services rather than anything unusual — this machine isn't running a web server, database, or SSH service. That said, ports like **445 (SMB)** and **16992 (Intel AMT)** are historically significant because they've been targeted in real attacks in the past (e.g. SMB was the entry point for WannaCry ransomware in 2017), so keeping Windows fully updated and firewall rules in place for these services matters even on a personal machine.

---

## Reflection: Weak Passwords + Open Ports = Real-World Risk

Weak passwords and unnecessary open ports are two of the most common ways attackers get into systems, and they compound each other. An open port is basically an unlocked door — it tells an attacker "there's a service here you can try to talk to." If that service (like SSH or a remote login panel) is protected by a weak, common, or reused password, the attacker doesn't need any advanced hacking skill at all — they can simply try common passwords until one works (a technique called brute-forcing), or use lists of passwords leaked from other breaches. This is exactly why real-world attacks so often follow this pattern: scan the internet for open ports, find a login service, then try weak/common passwords against it. Keeping unnecessary ports closed and enforcing strong, unique passwords are two of the simplest but most effective defenses any system can have.

---

*Prepared as part of the VortexTech Cyber Security Internship — Week 2 Task.*
