"""
Day 13: Submission & Review System
Cybersecurity Training Program
No external libraries required.
"""

import datetime
import os

REPORTS_FILE = "reports.txt"
REVIEWS_FILE = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_MIN = 3
HOMEWORK_MAX = 5


# ─────────────────────────────────────────────────────
# Utility helpers
# ─────────────────────────────────────────────────────

def timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def read_lines(filename):
    """Return all non-empty lines from a file, or [] if it doesn't exist."""
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def append_line(filename, line):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def count_reports():
    return len(read_lines(REPORTS_FILE))


def count_reviews():
    return len(read_lines(REVIEWS_FILE))


def count_goals():
    return len(read_lines(IMPROVEMENTS_FILE))


def progress_bar(current, target, width=20):
    filled = int(width * min(current, target) / target) if target > 0 else 0
    bar = "=" * filled + "-" * (width - filled)
    return f"[{bar}] {current}/{target}"


def divider():
    print("-" * 60)


# ─────────────────────────────────────────────────────
# F1 — Submit Report
# ─────────────────────────────────────────────────────

def submit_report():
    print("\n=== Submit Report ===")
    name    = input("Your name          : ").strip()
    scope   = input("Target scope       : ").strip()
    tools   = input("Tools used         : ").strip()
    finding = input("Key finding        : ").strip()
    impact  = input("Impact summary     : ").strip()

    if not all([name, scope, tools, finding, impact]):
        print("[!] All fields are required. Report not saved.")
        return

    report_num = count_reports() + 1
    line = (
        f"[REPORT #{report_num}] | {timestamp()} | Student: {name} | "
        f"Scope: {scope} | Tools: {tools} | "
        f"Finding: {finding} | Impact: {impact}"
    )
    append_line(REPORTS_FILE, line)
    print(f"\n[+] Report #{report_num} saved successfully.")


# ─────────────────────────────────────────────────────
# F2 — View All Reports
# ─────────────────────────────────────────────────────

def view_reports():
    print("\n=== All Reports ===")
    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("No reports submitted yet.")
        return
    for line in lines:
        print()
        for part in line.split("|"):
            print(f"  {part.strip()}")
        divider()


# ─────────────────────────────────────────────────────
# F3 — Add Peer Review
# ─────────────────────────────────────────────────────

def add_review():
    print("\n=== Add Peer Review ===")
    total = count_reports()
    if total == 0:
        print("No reports available to review.")
        return

    print(f"Available reports: #1 to #{total}")
    try:
        report_num = int(input("Report number to review: ").strip())
    except ValueError:
        print("[!] Invalid input.")
        return

    if not (1 <= report_num <= total):
        print(f"[!] Report #{report_num} does not exist.")
        return

    reviewer  = input("Your name (reviewer)   : ").strip()
    well_done = input("What was done well     : ").strip()
    improve   = input("What needs improvement : ").strip()

    while True:
        try:
            score = int(input("Score (1-10)           : ").strip())
            if 1 <= score <= 10:
                break
            print("[!] Score must be between 1 and 10.")
        except ValueError:
            print("[!] Please enter a number.")

    if not all([reviewer, well_done, improve]):
        print("[!] All fields are required. Review not saved.")
        return

    line = (
        f"[REVIEW] | {timestamp()} | For Report #{report_num} | "
        f"Reviewer: {reviewer} | Well done: {well_done} | "
        f"Improve: {improve} | Score: {score}/10"
    )
    append_line(REVIEWS_FILE, line)
    print(f"\n[+] Review for Report #{report_num} saved.")


# ─────────────────────────────────────────────────────
# F4 — View All Reviews
# ─────────────────────────────────────────────────────

def view_reviews():
    print("\n=== All Peer Reviews ===")
    lines = read_lines(REVIEWS_FILE)
    if not lines:
        print("No reviews submitted yet.")
        return
    for line in lines:
        print()
        for part in line.split("|"):
            print(f"  {part.strip()}")
        divider()


# ─────────────────────────────────────────────────────
# F5 — Add Improvement Goal
# ─────────────────────────────────────────────────────

def add_improvement_goal():
    print("\n=== Add Improvement Goal ===")
    current = count_goals()
    print(f"Goals logged: {current}  |  Homework target: {HOMEWORK_MIN}-{HOMEWORK_MAX}")

    goal = input("Enter your improvement goal: ").strip()
    if not goal:
        print("[!] Goal cannot be empty.")
        return

    goal_num = current + 1
    line = f"[GOAL #{goal_num}] | {timestamp()} | {goal}"
    append_line(IMPROVEMENTS_FILE, line)
    print(f"\n[+] Goal #{goal_num} saved.")

    if goal_num >= HOMEWORK_MIN:
        print(f"[*] Homework target met! ({goal_num} goals logged)")
    else:
        print(f"[>] {HOMEWORK_MIN - goal_num} more goal(s) needed to meet the homework target.")


# ─────────────────────────────────────────────────────
# F6 — View Improvement Goals
# ─────────────────────────────────────────────────────

def view_improvement_goals():
    print("\n=== Improvement Goals ===")
    lines = read_lines(IMPROVEMENTS_FILE)
    if not lines:
        print("No goals logged yet.")
    else:
        for line in lines:
            print()
            for part in line.split("|"):
                print(f"  {part.strip()}")
        divider()

    total = len(lines)
    if total < HOMEWORK_MIN:
        print(f"\n[!] Homework reminder: log at least {HOMEWORK_MIN - total} more goal(s) "
              f"(target: {HOMEWORK_MIN}-{HOMEWORK_MAX}).")
    else:
        print(f"\n[*] Homework target met with {total} goal(s).")


# ─────────────────────────────────────────────────────
# F7 — Class Dashboard
# ─────────────────────────────────────────────────────

def class_dashboard():
    print("\n=== Class Dashboard ===")
    divider()
    r  = count_reports()
    rv = count_reviews()
    g  = count_goals()

    print(f"  Reports submitted  : {r}")
    print(f"  Peer reviews done  : {rv}")
    print(f"  Improvement goals  : {g}")
    print()
    print(f"  Homework progress  : {progress_bar(g, HOMEWORK_MIN)}")
    if g >= HOMEWORK_MIN:
        print("  Status             : [*] Homework target met!")
    else:
        print(f"  Status             : [ ] {HOMEWORK_MIN - g} more goal(s) needed")
    print()
    print("  OWASP Reference:")
    print("  https://owasp.org/www-community/Vulnerability_Disclosure")
    divider()


# ─────────────────────────────────────────────────────
# Main menu
# ─────────────────────────────────────────────────────

MENU = """
+------------------------------------------+
|   Day 13 - Submission & Review System    |
+------------------------------------------+
|  1. Submit Report                        |
|  2. View All Reports                     |
|  3. Add Peer Review                      |
|  4. View All Reviews                     |
|  5. Add Improvement Goal                 |
|  6. View Improvement Goals               |
|  7. Class Dashboard                      |
|  8. Exit                                 |
+------------------------------------------+
"""

ACTIONS = {
    "1": submit_report,
    "2": view_reports,
    "3": add_review,
    "4": view_reviews,
    "5": add_improvement_goal,
    "6": view_improvement_goals,
    "7": class_dashboard,
}


def main():
    while True:
        print(MENU)
        choice = input("Enter choice (1-8): ").strip()
        if choice == "8":
            print("\nGoodbye! Keep hacking ethically.\n")
            break
        action = ACTIONS.get(choice)
        if action:
            action()
        else:
            print("[!] Invalid choice. Enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
