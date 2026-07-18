
import http.server
import socketserver
import json
from .scanner import Scanner
import os

PORT = 8080

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            html = """
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Secret Shield Dashboard</title>
                <style>
                    :root { --bg: #0f172a; --panel: #1e293b; --text: #f8fafc; --accent: #3b82f6; --critical: #ef4444; --high: #f97316; --medium: #eab308; }
                    body { font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; background-color: var(--bg); color: var(--text); margin: 0; padding: 0; display: flex; flex-direction: column; min-height: 100vh; }
                    header { background-color: var(--panel); padding: 1.5rem 2rem; border-bottom: 1px solid #334155; display: flex; align-items: center; justify-content: space-between; }
                    h1 { margin: 0; font-size: 1.5rem; display: flex; align-items: center; gap: 0.5rem; }
                    main { padding: 2rem; max-width: 1200px; margin: 0 auto; width: 100%; box-sizing: border-box; }
                    .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 2rem; }
                    .stat-card { background-color: var(--panel); padding: 1.5rem; border-radius: 0.5rem; border: 1px solid #334155; text-align: center; }
                    .stat-val { font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem; }
                    .table-container { background-color: var(--panel); border-radius: 0.5rem; border: 1px solid #334155; overflow: hidden; }
                    table { width: 100%; border-collapse: collapse; }
                    th, td { padding: 1rem; text-align: left; border-bottom: 1px solid #334155; }
                    th { background-color: rgba(0,0,0,0.2); font-weight: 600; text-transform: uppercase; font-size: 0.75rem; letter-spacing: 0.05em; }
                    tr:last-child td { border-bottom: none; }
                    tr:hover { background-color: rgba(255,255,255,0.02); }
                    .badge { padding: 0.25rem 0.75rem; border-radius: 9999px; font-size: 0.75rem; font-weight: 600; }
                    .badge.CRITICAL { background-color: rgba(239, 68, 68, 0.2); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.5); }
                    .badge.HIGH { background-color: rgba(249, 115, 22, 0.2); color: #fdba74; border: 1px solid rgba(249, 115, 22, 0.5); }
                    .badge.MEDIUM { background-color: rgba(234, 179, 8, 0.2); color: #fde047; border: 1px solid rgba(234, 179, 8, 0.5); }
                    .code-snippet { background: #000; padding: 0.5rem; border-radius: 0.25rem; font-family: monospace; color: #a5b4fc; font-size: 0.875rem; }
                    .file-path { color: #94a3b8; }
                    .loading { text-align: center; padding: 3rem; color: #94a3b8; font-size: 1.25rem; }
                </style>
            </head>
            <body>
                <header>
                    <h1>🛡️ Secret Shield Dashboard</h1>
                    <button onclick="scan()" style="background: var(--accent); color: white; border: none; padding: 0.5rem 1rem; border-radius: 0.25rem; cursor: pointer; font-weight: bold;">Scan Now</button>
                </header>
                <main>
                    <div id="content"><div class="loading">Fetching scan results...</div></div>
                </main>
                <script>
                    async function scan() {
                        document.getElementById('content').innerHTML = '<div class="loading">Scanning repository...</div>';
                        try {
                            const res = await fetch('/api/scan');
                            const data = await res.json();
                            render(data);
                        } catch (e) {
                            document.getElementById('content').innerHTML = `<div class="loading" style="color:var(--critical)">Error scanning: ${e.message}</div>`;
                        }
                    }
                    
                    function render(data) {
                        let crit = data.filter(r => r.severity === 'CRITICAL').length;
                        let high = data.filter(r => r.severity === 'HIGH').length;
                        let med = data.filter(r => r.severity === 'MEDIUM').length;
                        
                        let html = `
                            <div class="stats">
                                <div class="stat-card" style="border-top: 4px solid #94a3b8"><div class="stat-val">${data.length}</div><div style="color:#94a3b8">Total Secrets</div></div>
                                <div class="stat-card" style="border-top: 4px solid var(--critical)"><div class="stat-val" style="color:var(--critical)">${crit}</div><div style="color:#94a3b8">Critical</div></div>
                                <div class="stat-card" style="border-top: 4px solid var(--high)"><div class="stat-val" style="color:var(--high)">${high}</div><div style="color:#94a3b8">High</div></div>
                                <div class="stat-card" style="border-top: 4px solid var(--medium)"><div class="stat-val" style="color:var(--medium)">${med}</div><div style="color:#94a3b8">Medium</div></div>
                            </div>
                            <div class="table-container">
                                <table>
                                    <thead><tr><th>Severity</th><th>Type</th><th>Location</th><th>Match (Redacted)</th></tr></thead>
                                    <tbody>
                        `;
                        
                        if (data.length === 0) {
                            html += `<tr><td colspan="4" style="text-align:center; padding: 2rem; color: #10b981;">✅ No secrets found! Your code is safe.</td></tr>`;
                        } else {
                            data.sort((a,b) => {
                                const val = {CRITICAL:3, HIGH:2, MEDIUM:1};
                                return val[b.severity] - val[a.severity];
                            }).forEach(r => {
                                html += `
                                    <tr>
                                        <td><span class="badge ${r.severity}">${r.severity}</span></td>
                                        <td style="font-weight: 500">${r.secret_type}</td>
                                        <td><span class="file-path">${r.file}</span>:<span style="color:#fbbf24">${r.line}</span></td>
                                        <td><div class="code-snippet">${r.match.replace(/</g, "&lt;").replace(/>/g, "&gt;")}</div></td>
                                    </tr>
                                `;
                            });
                        }
                        
                        html += `</tbody></table></div>`;
                        document.getElementById('content').innerHTML = html;
                    }
                    
                    // Initial load
                    scan();
                </script>
            </body>
            </html>
            """
            self.wfile.write(html.encode('utf-8'))
            
        elif self.path == '/api/scan':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            scanner = Scanner(os.getcwd())
            results = scanner.scan_directory()
            
            self.wfile.write(json.dumps(results).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

def serve_web():
    with socketserver.TCPServer(("", PORT), DashboardHandler) as httpd:
        print(f"🌟 Secret Shield Web GUI running at http://localhost:{PORT}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("
Shutting down server...")
