
import argparse
import sys
import os
import colorama
from colorama import Fore, Style

from .scanner import Scanner
from .hook import install_hook
from .report import generate_json_report, generate_html_report
from .web import serve_web

def main():
    colorama.init(autoreset=True)
    parser = argparse.ArgumentParser(description="Secret Shield - AI-powered secret scanner")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # scan command
    scan_parser = subparsers.add_parser("scan", help="Scan a directory or file for secrets")
    scan_parser.add_argument("path", nargs="?", default=".", help="Path to scan")
    scan_parser.add_argument("--json", help="Export results to JSON file")
    scan_parser.add_argument("--html", help="Export results to HTML file")
    scan_parser.add_argument("--fail-on-secrets", action="store_true", help="Exit with code 1 if secrets are found")

    # install-hook command
    subparsers.add_parser("install-hook", help="Install git pre-commit hook")

    # serve command
    subparsers.add_parser("serve", help="Launch the Web GUI dashboard")

    args = parser.parse_args()

    if args.command == "install-hook":
        install_hook()
    elif args.command == "serve":
        serve_web()
    elif args.command == "scan":
        print(f"{Fore.CYAN}🛡️  Scanning {os.path.abspath(args.path)} for secrets...{Style.RESET_ALL}")
        scanner = Scanner(args.path)
        results = scanner.scan_directory()
        
        if not results:
            print(f"{Fore.GREEN}✅ No secrets found! You're good to go.{Style.RESET_ALL}")
            sys.exit(0)
            
        print(f"\n{Fore.RED}⚠️  Found {len(results)} potential secrets:{Style.RESET_ALL}\n")
        
        for r in results:
            color = Fore.RED if r["severity"] == "CRITICAL" else Fore.YELLOW if r["severity"] == "HIGH" else Fore.BLUE
            print(f"{color}[{r['severity']}]{Style.RESET_ALL} {r['secret_type']} in {Fore.CYAN}{r['file']}:{r['line']}{Style.RESET_ALL}")
            print(f"  Match: {r['match']}\n")
            
        if args.json:
            generate_json_report(results, args.json)
        if args.html:
            generate_html_report(results, args.html)
            
        if args.fail_on_secrets:
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
