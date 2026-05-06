#!/usr/bin/env python3
"""
Terminal intro banner — hacker style
Inspired by THECyb0rg Lab
Requires: pip install pyfiglet
"""

import time
import sys
import os

# ── ANSI color codes ────────────────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BLACK   = "\033[30m"
    RED     = "\033[31m"
    GREEN   = "\033[32m"
    YELLOW  = "\033[33m"
    BLUE    = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN    = "\033[36m"
    WHITE   = "\033[37m"
    BGREEN  = "\033[92m"   # Bright green
    BRED    = "\033[91m"
    BCYAN   = "\033[96m"
    BYELLOW = "\033[93m"
    BOLD    = "\033[1m"

# ── Helpers ─────────────────────────────────────────────────────────────────
def slow_print(text, delay=0.03, end="\n"):
    """Print text character by character."""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def line(tag, text, tag_color=C.BGREEN, text_color=C.BGREEN, delay=0.02):
    prefix = f"{tag_color}{tag}{C.RESET} {text_color}{text}{C.RESET}"
    slow_print(prefix, delay=delay)

def status(msg, delay=0.04):
    slow_print(f"{C.CYAN}[-]{C.RESET} {msg}", delay=delay)

def banner_ascii():
    """Fallback ASCII banner (no dependencies)."""
    art = r"""
 _____ _   _ _____    _   _    _    ____ _  _______ ____
|_   _| | | | ____|  | | | |  / \  / ___| |/ / ____|  _ \
  | | | |_| |  _|    | |_| | / _ \| |   | ' /|  _| | |_) |
  | | |  _  | |___   |  _  |/ ___ \ |___| . \| |___|  _ <
  |_| |_| |_|_____|  |_| |_/_/   \_\____|_|\_\_____|_| \_\
    """
    print(f"{C.BGREEN}{art}{C.RESET}")

def banner_figlet(name="THE HACKER"):
    """Fancy banner using pyfiglet (install with pip install pyfiglet)."""
    try:
        import pyfiglet
        fig = pyfiglet.figlet_format(name, font="doom")   # try: banner, doom, graffiti
        print(f"{C.BGREEN}{fig}{C.RESET}")
    except ImportError:
        banner_ascii()

# ── Main intro ───────────────────────────────────────────────────────────────
def run_intro():
    os.system("clear" if os.name == "posix" else "cls")

    # ── Fake shell prompt
    slow_print(f"{C.BGREEN}─({C.RED}root{C.CYAN}@{C.BGREEN}HackerPC{C.BGREEN})─[{C.WHITE}~/tools{C.BGREEN}]{C.RESET}")
    slow_print(f"{C.BGREEN}# {C.WHITE}sh ./intro.ai 2>/dev/null{C.RESET}\n")
    time.sleep(0.3)

    # ── Big banner
    banner_figlet("THE HACKER ROM")   # ← change this to your handle

    slow_print(f"{C.WHITE}                          7h h4ck3r's pl4ygr0und{C.RESET}\n")
    time.sleep(0.4)

    # ── Loading animation
    for msg in ["Loading ....", "Executing commands ...."]:
        slow_print(f"{C.CYAN}[-]{C.RESET} {msg}", delay=0.05)
        time.sleep(0.3)

    slow_print(f"\n{C.BRED}[!] Output:{C.RESET}")
    time.sleep(0.2)

    # ── Info lines  ── edit these to match YOUR profile ──────────────────
    info_lines = [
        ("[+]", "YourHandle is a vulnerability research lab hunting for unknown cyber threats!", C.BRED, C.BRED),
        ("[+]", "Phearin (Codename: #YourHandle)",                                          C.BRED, C.BRED),
        ("[+]", "OSCP, CEH, CRTO, CRTE Certified",                                              C.BRED, C.BRED),
        ("[+]", "@ DVWA-Lab:",                                                               C.BRED, C.BRED),
        ("[-]", "  - Founder",                                                                   C.CYAN, C.BGREEN),
        ("[-]", "  - 0-Day Hunter",                                                              C.CYAN, C.BGREEN),
        ("[-]", "  - Author",                                                                    C.CYAN, C.BGREEN),
        ("[+]", "Red Team Lead @ SALACYBER",                                                   C.BRED, C.BRED),
        ("[+]", "Member @ Bug Bounty Platform",                                                  C.BRED, C.BRED),
        ("[+]", "Instructor @ Online Platform",                                                  C.BRED, C.BRED),
        ("[*]", "Misc:",                                                                          C.BYELLOW, C.BYELLOW),
        ("[!]", "Publications and research hosted @:",                                           C.BRED, C.BRED),
        ("[-]", "  - https://github.com/YourHandle",                                            C.CYAN, C.BGREEN),
        ("[-]", "  - https://yourwebsite.com",                                                   C.CYAN, C.BGREEN),
    ]

    for tag, text, tc, vc in info_lines:
        slow_print(f"      {tc}{tag}{C.RESET} {vc}{text}{C.RESET}", delay=0.02)
        time.sleep(0.05)

    print()
    slow_print(f"{C.CYAN}[-]{C.RESET} Done!\n", delay=0.05)

if __name__ == "__main__":
    run_intro()
