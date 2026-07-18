
import re

# Format: (Name, Regex, Severity)
PATTERNS = [
    ("AWS Access Key ID", r"AKIA[0-9A-Z]{16}", "CRITICAL"),
    ("AWS Secret Access Key", r"(?i)aws_secret_access_key.{0,20}['"][0-9a-zA-Z/+]{40}['"]", "CRITICAL"),
    ("GitHub Token", r"(gh[pousr]_[a-zA-Z0-9]{36}|github_pat_[a-zA-Z0-9]{22}_[a-zA-Z0-9]{59})", "CRITICAL"),
    ("Stripe Standard API Key", r"sk_live_[0-9a-zA-Z]{24}", "CRITICAL"),
    ("Stripe Restricted API Key", r"rk_live_[0-9a-zA-Z]{24}", "CRITICAL"),
    ("Google API Key", r"AIza[0-9A-Za-z\-_]{35}", "HIGH"),
    ("Slack Token", r"xox[baprs]-[0-9]{12}-[0-9]{12}-[0-9a-zA-Z]{24}", "CRITICAL"),
    ("RSA Private Key", r"-----BEGIN RSA PRIVATE KEY-----", "CRITICAL"),
    ("SSH Private Key", r"-----BEGIN OPENSSH PRIVATE KEY-----", "CRITICAL"),
    ("PGP Private Key", r"-----BEGIN PGP PRIVATE KEY BLOCK-----", "CRITICAL"),
    ("Generic Password/Secret", r"(?i)(password|secret|passwd|pwd|db_pass).{0,10}[:=].{0,5}['"][^\s]{5,30}['"]", "MEDIUM"),
    ("Database URL", r"(?i)(postgres|mysql|redis|mongodb)://[a-zA-Z0-9_-]+:[^@]+@[a-zA-Z0-9_.-]+:[0-9]+", "HIGH"),
    ("JWT Token", r"eyJ[a-zA-Z0-9_-]*\.[a-zA-Z0-9_-]*\.[a-zA-Z0-9_-]*", "MEDIUM"),
]

COMPILED_PATTERNS = [
    (name, re.compile(pattern), severity) for name, pattern, severity in PATTERNS
]
