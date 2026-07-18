
import os
from .patterns import COMPILED_PATTERNS
from .config import load_config
import re

class Scanner:
    def __init__(self, path="."):
        self.root_path = os.path.abspath(path)
        self.config = load_config(self.root_path)
        self.ignore_paths = [os.path.join(self.root_path, p) for p in self.config.get("ignore_paths", [])]
        
        self.patterns = COMPILED_PATTERNS.copy()
        
        for custom in self.config.get("custom_patterns", []):
            if isinstance(custom, dict) and "name" in custom and "regex" in custom:
                self.patterns.append((
                    custom["name"], 
                    re.compile(custom["regex"]), 
                    custom.get("severity", "HIGH")
                ))

    def should_ignore(self, path):
        for ignore_path in self.ignore_paths:
            if path.startswith(ignore_path) or ignore_path in path:
                return True
        return False
        
    def is_allowed(self, match_string):
        for allowed in self.config.get("allow_rules", []):
            if allowed in match_string:
                return True
        return False

    def scan_file(self, file_path):
        results = []
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                for line_no, line in enumerate(lines, 1):
                    for name, regex, severity in self.patterns:
                        for match in regex.finditer(line):
                            match_str = match.group()
                            if not self.is_allowed(match_str):
                                results.append({
                                    "file": os.path.relpath(file_path, self.root_path),
                                    "line": line_no,
                                    "secret_type": name,
                                    "severity": severity,
                                    "match": match_str[:3] + "***" + match_str[-3:] if len(match_str) > 6 else "***"
                                })
        except Exception:
            pass # Skip unreadable/binary files
        return results

    def scan_directory(self):
        all_results = []
        for root, dirs, files in os.walk(self.root_path):
            dirs[:] = [d for d in dirs if not self.should_ignore(os.path.join(root, d))]
            
            for file in files:
                file_path = os.path.join(root, file)
                if not self.should_ignore(file_path):
                    all_results.extend(self.scan_file(file_path))
        return all_results
