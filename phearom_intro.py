#!/usr/bin/env python3
"""
Terminal intro banner — Phearom Key
Web Security Fundamental Course
Run: python3 phearom_intro.py
"""

import time
import sys
import os

class C:
    RESET   = "\033[0m"
    GREEN   = "\033[32m"
    BGREEN  = "\033[92m"
    RED     = "\033[31m"
    BRED    = "\033[91m"
    CYAN    = "\033[36m"
    BCYAN   = "\033[96m"
    YELLOW  = "\033[33m"
    BYELLOW = "\033[93m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"
    BOLD    = "\033[1m"
    BLUE    = "\033[94m"

def slow_print(text, delay=0.025, end="\n"):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def pause(t=0.35):
    time.sleep(t)

def run():
    os.system("clear" if os.name == "posix" else "cls")

    # ── Fake shell prompt ────────────────────────────────────────────────────
    slow_print(
        f"{C.BGREEN}─({C.BRED}root{C.CYAN}@{C.BGREEN}Ph3@R0M{C.BGREEN})─"
        f"[{C.WHITE}~/WebSecurity{C.BGREEN}]{C.RESET}",
        delay=0.03
    )
    slow_print(f"{C.BGREEN}# {C.WHITE}sh ./PhearomKey.ai 2>/dev/null{C.RESET}\n", delay=0.03)
    pause(0.4)

    # ── ASCII Banner ─────────────────────────────────────────────────────────
    banner = r"""
 ██████╗ ██╗  ██╗███████╗ █████╗ ██████╗  ██████╗ ███╗   ███╗
 ██╔══██╗██║  ██║██╔════╝██╔══██╗██╔══██╗██╔═══██╗████╗ ████║
 ██████╔╝███████║█████╗  ███████║██████╔╝██║   ██║██╔████╔██║
 ██╔═══╝ ██╔══██║██╔══╝  ██╔══██║██╔══██╗██║   ██║██║╚██╔╝██║
 ██║     ██║  ██║███████╗██║  ██║██║  ██║╚██████╔╝██║ ╚═╝ ██║
 ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝

"""
    print(f"{C.BCYAN}{banner}{C.RESET}")
    slow_print(
        f"{C.WHITE}              W e b   S e c u r i t y   F u n d a m e n t a l{C.RESET}\n",
        delay=0.04
    )
    pause(0.5)

    # ── Loading ──────────────────────────────────────────────────────────────
    for msg in ["Loading ....", "Initializing modules ....", "Executing ...."]  :
        slow_print(f"{C.CYAN}[-]{C.RESET} {msg}", delay=0.04)
        pause(0.3)

    print()
    slow_print(f"{C.BRED}[!] Output:{C.RESET}", delay=0.03)
    pause(0.2)

    # ── Info lines ────────────────────────────────────────────────────────────
    lines = [
        ("BRED",   "[+]", "Phearom Key — Web Security Instructor & Researcher"),
        ("BRED",   "[+]", "Codename: #Ph3@R0M"),
        ("BRED",   "[+]", "Course: Web Security Fundamental"),
        ("BCYAN",  "[-]", "  - HTTP Basic & API Fundamental"),
        ("BCYAN",  "[-]", "  - Information Gathering / Reconnaissance"),
        ("BCYAN",  "[-]", "  - File Inclusion (LFI / RFI)"),
        ("BRED",   "[+]", "@ Course Details:"),
        ("BYELLOW","[-]", "  - $10 USD per Document"),
        ("BYELLOW","[-]", "  - Recorded Video included"),
        ("BYELLOW","[-]", "  - Live Teaching via Microsoft Teams"),
        ("BYELLOW","[-]", "  - Telegram Community for Q&A and Discussion"),
        ("BRED",   "[*]", "Contact & Resources:"),
        ("BCYAN",  "[!]", "  - Telegram : t.me/PhearomInfoSec"),
        ("BCYAN",  "[!]", "  - Email    : infosecphearom@gmail.com"),
    ]

    color_map = {
        "BRED": C.BRED, "BCYAN": C.BCYAN,
        "BYELLOW": C.BYELLOW, "BGREEN": C.BGREEN
    }

    for color_key, tag, text in lines:
        col = color_map.get(color_key, C.WHITE)
        slow_print(f"      {col}{tag}{C.RESET} {col}{text}{C.RESET}", delay=0.02)
        pause(0.06)

    # ── Divider ──────────────────────────────────────────────────────────────
    print()
    slow_print(f"{C.GRAY}{'─' * 62}{C.RESET}", delay=0.005)
    slow_print(
        f"  {C.BGREEN}[✓]{C.RESET} {C.WHITE}Ready to hack the web — the legal way.{C.RESET}",
        delay=0.03
    )
    slow_print(f"{C.GRAY}{'─' * 62}{C.RESET}", delay=0.005)
    print()
    slow_print(f"{C.CYAN}[-]{C.RESET} Done!\n", delay=0.04)

if __name__ == "__main__":
    run()
