#!/usr/bin/env python3
"""
Terminal intro banner — KEY Phearom
Offensive Security Student @ RUPP
Run: python3 phearom_intro.py
Optional: pip3 install pyfiglet
"""

import time
import sys
import os

class C:
    RESET   = "\033[0m"
    BGREEN  = "\033[92m"
    BRED    = "\033[91m"
    BCYAN   = "\033[96m"
    BYELLOW = "\033[93m"
    WHITE   = "\033[97m"
    CYAN    = "\033[36m"
    GREEN   = "\033[32m"
    RED     = "\033[31m"
    GRAY    = "\033[90m"

def slow_print(text, delay=0.022, end="\n"):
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
        # Two-line banner
        line1 = pyfiglet.figlet_format("KEY", font="doom").rstrip()
        line2 = pyfiglet.figlet_format("Phearom", font="doom").rstrip()
        print(f"{C.BCYAN}{line1}{C.RESET}")
        print(f"{C.BGREEN}{line2}{C.RESET}")
    except ImportError:
        art = r"""
  _  _______   __  ____  _                                
 | |/ / ____| \ \/ /  _ \| |__   ___  __ _ _ __ ___  _ __ ___  
 | ' /|  _|    \  /| |_) | '_ \ / _ \/ _` | '__/ _ \| '_ ` _ \ 
 | . \| |___   /  \|  __/| | | |  __/ (_| | | | (_) | | | | | |
 |_|\_\_____| /_/\_\_|   |_| |_|\___|\__,_|_|  \___/|_| |_| |_|
        """
        print(f"{C.BCYAN}{art}{C.RESET}")

def run():
    os.system("clear" if os.name == "posix" else "cls")

    # ── Prompt ───────────────────────────────────────────────────────────────
    slow_print(
        f"{C.BGREEN}─({C.BRED}root{C.CYAN}@{C.BGREEN}K3Y-Ph3@R0M{C.BGREEN})"
        f"─[{C.WHITE}~/offsec{C.BGREEN}]{C.RESET}",
        delay=0.03
    )
    slow_print(f"{C.BGREEN}# {C.WHITE}sh ./KeyPhearom.ai 2>/dev/null{C.RESET}\n", delay=0.03)
    pause(0.4)

    # ── Banner ───────────────────────────────────────────────────────────────
    banner()

    slow_print(
        f"\n{C.WHITE}        \"M0t1v4t3d · D3t41l-0r13nt3d · 0ff3ns1v3 M1nds3t\"{C.RESET}\n",
        delay=0.03
    )
    pause(0.5)

    # ── Loading ──────────────────────────────────────────────────────────────
    for msg in [
        "Loading profile ....",
        "Scanning certifications ....",
        "Initializing recon tools ....",
        "Executing ...."
    ]:
        slow_print(f"{C.CYAN}[-]{C.RESET} {msg}", delay=0.04)
        pause(0.25)

    print()
    slow_print(f"{C.BRED}[!] Output:{C.RESET}", delay=0.03)
    pause(0.2)

    # ── Profile ──────────────────────────────────────────────────────────────
    sections = [
        # (tag_color, text_color, tag, text)

        # Identity
        (C.BRED, C.BRED,    "[+]", "KEY Phearom — IT Student & Offensive Security Enthusiast"),
        (C.BRED, C.BRED,    "[+]", "DOB: 11 July 2004  |  Kampong Cham Province, Cambodia"),
        (C.BRED, C.BRED,    "[+]", "Location: Phnom Penh, Cambodia"),
        (C.BRED, C.BRED,    "[+]", "Codename: #Ph3@R0M"),

        # Education
        (C.BRED, C.BRED,    "[+]", "@ Education:"),
        (C.CYAN, C.BGREEN,  "[-]", "  - B.Sc. Information Technology Engineering @ RUPP"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Year 1  |  GPA: 3.60 / 4.00  (2024-2025)"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Sem 1 GPA: 3.41  |  Sem 2 GPA: 3.80"),

        # Certifications
        (C.BRED, C.BRED,    "[+]", "@ Certifications:"),
        (C.CYAN, C.BGREEN,  "[-]", "  - SalaCyber Web Hacking Essential (S.W.H.E)     [Oct 2025]  cert# SC3020487"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Ethical Hacker — Cisco Networking Academy      [Jul 2025]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Cyber Threat Management — Proseth/Cisco        [Oct 2025]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Cyber Threat Intelligence 101 — arcX           [Jul 2025]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Intro to Cybersecurity — SalaCyber/Cisco       [Feb 2026]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Intro to IoT & Digital Transformation — Cisco  [Aug 2025]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - English for IT 1 — Cisco / OpenEDG             [Aug 2025]"),
        (C.CYAN, C.BGREEN,  "[-]", "  - General English CEFR B2 — DPSS                 [Oct 2025]"),

        # Skills
        (C.BRED, C.BRED,    "[+]", "@ Skills:"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Web Security / Offensive Security"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Front-End & Back-End Web Development"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - Network Configuration & IT Security"),
        (C.BYELLOW, C.BYELLOW, "[-]", "  - C/C++ Programming  |  Problem Solving"),

        # Work Experience
        (C.BRED, C.BRED,    "[+]", "@ Work Experience:"),
        (C.CYAN, C.BCYAN,   "[-]", "  - Mentor Scratch & E-Robot                  [Jan 2026 - Present]"),
        (C.CYAN, C.BCYAN,   "[-]", "  - IT Support @ Chompuvorn High School        [May 2025 - Dec 2025]"),

        # Projects
        (C.BRED, C.BRED,    "[+]", "@ Projects:"),
        (C.CYAN, C.BGREEN,  "[-]", "  - Coffee-Shop Website (Responsive Front-End) [Apr 2025 - Jun 2025]"),

        # Contact
        (C.BRED, C.BRED,    "[*]", "Contact & Social:"),
        (C.CYAN, C.BGREEN,  "[!]", "  - Phone    : +855-17-274378"),
        (C.CYAN, C.BGREEN,  "[!]", "  - Email    : infosecphearom@gmail.com"),
        (C.CYAN, C.BGREEN,  "[!]", "  - Telegram : @PhearomInfoSec"),
    ]

    for tc, vc, tag, text in sections:
        slow_print(f"      {tc}{tag}{C.RESET} {vc}{text}{C.RESET}", delay=0.018)
        pause(0.045)

    # ── Footer ───────────────────────────────────────────────────────────────
    print()
    slow_print(f"{C.GRAY}{'─' * 66}{C.RESET}", delay=0.003)
    slow_print(
        f"  {C.BGREEN}[+]{C.RESET} {C.WHITE}RUPP x SalaCyber — H4ck1ng th3 w0rld, 0n3 vuln at a t1m3.{C.RESET}",
        delay=0.022
    )
    slow_print(f"{C.GRAY}{'─' * 66}{C.RESET}", delay=0.003)
    print()
    slow_print(f"{C.CYAN}[-]{C.RESET} Done!\n", delay=0.04)

if __name__ == "__main__":
    run()
