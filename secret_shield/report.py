
import json
import os

def generate_json_report(results, path="secret_shield_report.json"):
    with open(path, "w") as f:
        json.dump(results, f, indent=4)
    print(f"📄 JSON report generated: {path}")

def generate_html_report(results, path="secret_shield_report.html"):
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Secret Shield Report</title>
        <style>
            body {{ font-family: -apple-system, sans-serif; background: #1e1e1e; color: #fff; padding: 2rem; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 1rem; }}
            th, td {{ padding: 10px; border-bottom: 1px solid #333; text-align: left; }}
            th {{ background: #2d2d2d; }}
            .CRITICAL {{ color: #ff4444; font-weight: bold; }}
            .HIGH {{ color: #ff8800; font-weight: bold; }}
            .MEDIUM {{ color: #ffcc00; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>🛡️ Secret Shield Report</h1>
        <p>Total secrets found: {len(results)}</p>
        <table>
            <tr><th>File</th><th>Line</th><th>Type</th><th>Severity</th><th>Match (Redacted)</th></tr>
            {"".join(f"<tr><td>{r['file']}</td><td>{r['line']}</td><td>{r['secret_type']}</td><td class='{r['severity']}'>{r['severity']}</td><td>{r['match']}</td></tr>" for r in results)}
        </table>
    </body>
    </html>
    """
    with open(path, "w") as f:
        f.write(html_content)
    print(f"📄 HTML report generated: {path}")
