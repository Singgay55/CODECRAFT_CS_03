# Task 03 — Simple TCP Port Scanner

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

> ⚠️ **Legal note**: Only scan hosts you **own** or have explicit permission to test.

## 📁 Files
- `port_scanner.py` — main script
- `requirements.txt` — Python dependencies
- `results.csv` — (optional) saved output

## 🛠 Requirements
- Python 3.8+
- No external libraries needed (uses Python standard library)

## 📸 LinkedIn Post Template
> **Task 03 Completed — TCP Port Scanner (CodeCraft Internship)**  
> Built a multithreaded TCP port scanner in Python with optional banner grabbing and CSV export. Great exercise in sockets, concurrency, and basic service fingerprinting.  
> GitHub: *link-to-repo*  
> #CyberSecurity #Python #PortScanning #BlueTeam #CodeCraft #LearningInPublic

---

**Author:** Qammar Abbas
