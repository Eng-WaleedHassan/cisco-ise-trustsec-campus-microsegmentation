#!/usr/bin/env python3
"""
Cisco ISE Session & Posture Compliance Auditor.
Reads ISE ERS/MnT session export JSON and highlights MAB fallbacks,
unassigned SGTs, and failed 802.1X authentications.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description="Audit Cisco ISE active sessions for 802.1X/SGT compliance.")
    ap.add_argument("--input", required=True, help="Path to ISE sessions JSON file")
    args = ap.parse_args()

    sessions = json.loads(Path(args.input).read_text(encoding="utf-8"))
    methods = Counter(s.get("auth_method", "Unknown") for s in sessions)
    issues = [s for s in sessions if s.get("status") != "Authenticated" or not s.get("sgt") or s.get("sgt") == "Quarantine"]

    print("# Cisco ISE Campus NAC & SGT Posture Audit")
    print(f"- Total Sessions Audited: **{len(sessions)}**")
    print(f"- Auth Methods Breakdown: {dict(methods)}")
    print(f"- Non-Compliant / Quarantine / Missing SGT: **{len(issues)}**\n")
    if issues:
        print("| MAC | Switch | Port | Method | SGT | Status |")
        print("|---|---|---|---|---|---|")
        for i in issues:
            print(f"| `{i['mac']}` | {i['switch']} | {i['port']} | {i['auth_method']} | {i.get('sgt','NONE')} | {i['status']} |")

if __name__ == "__main__":
    main()
