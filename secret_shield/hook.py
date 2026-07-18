
import os
import sys

HOOK_SCRIPT = """#!/bin/bash
# Secret Shield Pre-commit Hook

echo "🛡️ Running Secret Shield..."
secret-shield scan . --fail-on-secrets

if [ $? -ne 0 ]; then
    echo "❌ Commit blocked: Secrets detected! Remove them or add to allow_rules in .secretshield.yml"
    exit 1
fi
"""

def install_hook():
    git_dir = os.path.join(".git", "hooks")
    if not os.path.exists(".git"):
        print("Error: Not a git repository.")
        sys.exit(1)
        
    hook_path = os.path.join(git_dir, "pre-commit")
    
    with open(hook_path, "w") as f:
        f.write(HOOK_SCRIPT)
        
    os.chmod(hook_path, 0o755)
    print("✅ Secret Shield pre-commit hook installed successfully at .git/hooks/pre-commit")
