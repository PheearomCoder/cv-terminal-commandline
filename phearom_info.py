#!/usr/bin/env python3
"""
Terminal intro banner — Phearom Key
Offensive Security Student @ RUPP & Salacyber
Run: python3 phearom_intro.py
Optional: pip3 install pyfiglet  (for big banner)
"""

import time
import sys
import os

class C:
    RESET   = "\033[0m"
    RED     = "\033[31m"
    GREEN   = "\033[32m"
    CYAN    = "\033[36m"
    WHITE   = "\033[97m"
    BGREEN  = "\033[92m"
    BRED    = "\033[91m"
    BCYAN   = "\033[96m"
    BYELLOW = "\033[93m"
    GRAY    = "\033[90m"

def slow_print(text, delay=0.025, end="\n"):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def pause(t=0.3):
    time.sleep(t)

def banner():
    try:
        import pyfiglet
        fig = pyfiglet.figlet_format("Ph3@R0M", font="doom")
        print(f"{C.BCYAN}{fig}{C.RESET}")
    except ImportError:
        art = r"""
  ____  _     _____ ____  ___  __  __
 |  _ \| |__ |___ /|  _ \/ _ \|  \/  |
 | |_) | '_ \  |_ \| |_) | | | | |\/| |
 |  __/| | | |___) |  _ <| |_| | |  | |
 |_|   |_| |_|____/|_| \_\\___/|_|  |_|
        """
        print(f"{C.BCYAN}{art}{C.RESET}")

def run():
    os.system("clear" if os.name == "posix" else "cls")

    # ── Shell prompt ─────────────────────────────────────────────────────────
    slow_print(
        f"{C.BGREEN}─({C.BRED}root{C.CYAN}@{C.BGREEN}Ph3@R0M-PC{C.BGREEN})"
        f"─[{C.WHITE}~/offsec{C.BGREEN}]{C.RESET}",
        delay=0.03
    )
    slow_print(f"{C.BGREEN}# {C.WHITE}sh ./Ph3@R0M.ai 2>/dev/null{C.RESET}\n", delay=0.03)
    pause(0.4)

    # ── Banner ───────────────────────────────────────────────────────────────
    banner()

    slow_print(
        f"{C.WHITE}            \"Th3 0ff3ns1v3 M1nds3t — H4ck to L34rn\"{C.RESET}\n",
        delay=0.035
    )
    pause(0.5)

    # ── Loading ──────────────────────────────────────────────────────────────
    for msg in ["Loading modules ....", "Initializing recon tools ....", "Executing ...."]:
        slow_print(f"{C.CYAN}[-]{C.RESET} {msg}", delay=0.04)
        pause(0.28)

    print()
    slow_print(f"{C.BRED}[!] Output:{C.RESET}", delay=0.03)
    pause(0.2)

    # ── Profile lines ─────────────────────────────────────────────────────────
    lines = [
        (C.BRED,    C.BRED,    "[+]", "Phearom Key — Offensive Security Student & Web Hacker"),
        (C.BRED,    C.BRED,    "[+]", "Codename: #Ph3@R0M"),
        (C.BRED,    C.BRED,    "[+]", "Completed: Web Hacking Essential @ Salacyber"),
        (C.BRED,    C.BRED,    "[+]", "Student @ RUPP — Royal University of Phnom Penh"),
        (C.BRED,    C.BRED,    "[+]", "Major: Information Technology / Cybersecurity"),
        (C.BRED,    C.BRED,    "[+]", "@ Offensive Security Journey:"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - Web Hacking Essential           [+] Completed"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - Information Gathering & Recon   [+] Completed"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - File Inclusion (LFI/RFI)        [+] Completed"),
        (C.CYAN,    C.BCYAN,   "[-]", "  - Bug Bounty Hunting              [~] In Progress"),
        (C.CYAN,    C.BCYAN,   "[-]", "  - OSCP Preparation                [~] In Progress"),
        (C.BRED,    C.BRED,    "[+]", "@ Training & Community:"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Offensive Sec Training @ Salacyber"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Web Security Courses @ Phearom Key Lab"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Telegram Community for Cybersecurity Learners"),
        (C.BRED,    C.BRED,    "[*]", "Misc:"),
        (C.BRED,    C.BRED,    "[!]", "Find me & resources @:"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - GitHub   : github.com/PhearomKey"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - Telegram : t.me/PhearomKey"),
        (C.CYAN,    C.BGREEN,  "[-]", "  - Email    : phearomkey@example.com"),
    ]

    for tc, vc, tag, text in lines:
        slow_print(f"      {tc}{tag}{C.RESET} {vc}{text}{C.RESET}", delay=0.02)
        pause(0.055)

    # ── Footer ───────────────────────────────────────────────────────────────
    print()
    slow_print(f"{C.GRAY}{'─' * 60}{C.RESET}", delay=0.004)
    slow_print(
        f"  {C.BGREEN}[+]{C.RESET} {C.WHITE}RUPP x Salacyber — Learning to break things the right way.{C.RESET}",
        delay=0.025
    )
    slow_print(f"{C.GRAY}{'─' * 60}{C.RESET}", delay=0.004)
    print()
    slow_print(f"{C.CYAN}[-]{C.RESET} Done!\n", delay=0.04)

if __name__ == "__main__":
    run()
