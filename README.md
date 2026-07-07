# ZIP Password Bruteforce Tool

A lightweight Python utility for testing ZIP passwords during ransomware triage. Implements a dictionary attack using byte‑encoded wordlists and safe extraction handling. Designed to demonstrate weak key recovery and practical incident‑response techniques.

## Features
- Dictionary-based bruteforce attack
- Safe ZIP extraction with error handling
- Byte-encoded password processing
- Realistic ransomware triage scenario

## How It Works
The script loads an encrypted ZIP file and iterates through a wordlist.  
Each password is tested using `zipfile.extractall()`.  
If extraction succeeds, the correct password is printed and the process stops.

## Usage
Place `enc.zip` and a wordlist (e.g., `rockyou.txt`) in the project directory.

Run:
```bash
python bruteforce.py
Requirements
Python 3.x

zipfile module (built-in)

A password wordlist (e.g., rockyou.txt)

What I Learned
How ZIP encryption handles passwords

Why passwords must be bytes, not strings

Using context managers for safe file handling

How bruteforce logic applies in real IR scenarios

Disclaimer
For educational and incident-response learning only.


---

