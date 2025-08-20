# Task 03 TCP Port Scanner

A fast, lightweight **TCP port scanner** built in Python as part of the CodeCraft Cybersecurity Internship.

## ✨ Features
- Scan a range or list of ports (e.g., `1-1024` or `22,80,443`)
- **Concurrent scanning** for speed
- Optional **banner grabbing** to fingerprint services
- **CSV export** of results
- Works on Windows, macOS, and Linux (Python 3.8+)

## 🧪 Quick Start
```bash
pip install -r requirements.txt
python port_scanner.py --host 127.0.0.1 --ports 1-1024
```

Common examples:
```bash
# Scan common ports
python port_scanner.py --host scanme.nmap.org --ports 22,80,443

# Scan full range with banner grabbing and save CSV
python port_scanner.py --host scanme.nmap.org --ports 1-1024 --banner --csv results.csv
```

**Author:** Qammar Abbas
