import os
import sys
import json
import time
import argparse
from dotenv import load_dotenv
from agents.orchestrator import Orchestrator

load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="AI Code Reviewer - Multi-Agent System")
    parser.add_argument("--file", required=True, help="Path to the code file to review")
    parser.add_argument("--verbose", action="store_true", help="Show detailed agent activity")
    parser.add_argument("--output", help="Export report to file (e.g. report.json or report.md)")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found.")
        sys.exit(1)

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not set in your .env file.")
        sys.exit(1)

    with open(args.file, "r") as f:
        code = f.read()

    print("\n" + "="*55)
    print("  AI Code Reviewer — Multi-Agent System")
    print("  Powered by Google Gemini (Free)")
    print("="*55)
    print(f"  Reviewing: {args.file}\n")

    start = time.time()
    orchestrator = Orchestrator(api_key=api_key, verbose=args.verbose)
    report = orchestrator.run(code=code, filename=args.file)
    elapsed = round(time.time() - start, 1)

    print_report(report, elapsed)

    if args.output:
        export_report(report, args.output)
        print(f"\n  Report saved to: {args.output}")

    print("="*55 + "\n")

def print_report(report, elapsed):
    issues = report.get("issues", [])
    suggestions = report.get("suggestions", [])
    tokens = report.get("tokens_used", "N/A")

    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    issues.sort(key=lambda x: severity_order.get(x.get("severity", "low"), 3))

    icons = {"critical": "[CRIT]", "high": "[HIGH]", "medium": "[MED] ", "low": "[LOW] "}

    print("\n  ISSUES FOUND\n" + "-"*55)
    if issues:
        for i in issues:
            icon = icons.get(i.get("severity", "low"), "[INFO]")
            print(f"  {icon} {i.get('message', '')}")
            print(f"         Agent: {i.get('agent', '')} | Line: {i.get('line', 'N/A')}\n")
    else:
        print("  No issues found. Code looks clean!\n")

    print("  OPTIMIZATION SUGGESTIONS\n" + "-"*55)
    if suggestions:
        for s in suggestions:
            print(f"  -> {s.get('message', '')}")
    else:
        print("  No suggestions.\n")

    print("\n" + "-"*55)
    total_issues = len(issues)
    critical = sum(1 for i in issues if i.get("severity") == "critical")
    print(f"  TOTAL: {total_issues} issues ({critical} critical) | {len(suggestions)} suggestions")
    print(f"  Time: {elapsed}s | Tokens used: {tokens}")

def export_report(report, path):
    if path.endswith(".json"):
        with open(path, "w") as f:
            json.dump(report, f, indent=2)
    elif path.endswith(".md"):
        lines = ["# Code Review Report\n"]
        lines.append("## Issues\n")
        for i in report.get("issues", []):
            lines.append(f"- **[{i.get('severity','').upper()}]** {i.get('message','')} *(Agent: {i.get('agent','')})*\n")
        lines.append("\n## Suggestions\n")
        for s in report.get("suggestions", []):
            lines.append(f"- {s.get('message','')}\n")
        with open(path, "w") as f:
            f.writelines(lines)

if __name__ == "__main__":
    main()
