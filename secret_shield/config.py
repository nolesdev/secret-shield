
import os
import yaml

DEFAULT_CONFIG = {
    "ignore_paths": [".git", "node_modules", "venv", ".venv", "__pycache__"],
    "allow_rules": [],
    "custom_patterns": []
}

def load_config(path="."):
    config_file = os.path.join(path, ".secretshield.yml")
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r') as f:
                loaded = yaml.safe_load(f)
                if loaded:
                    config.update(loaded)
        except Exception:
            pass # Use defaults if yaml loading fails (e.g. no yaml installed, we are keeping deps light)
            
            # Simple fallback parser if PyYAML isn't there
            try:
                with open(config_file, 'r') as f:
                    lines = f.readlines()
                    current_key = None
                    for line in lines:
                        line = line.strip()
                        if not line or line.startswith('#'): continue
                        if line.endswith(':'):
                            current_key = line[:-1]
                        elif line.startswith('- ') and current_key in config:
                            val = line[2:].strip().strip('"').strip("'")
                            config[current_key].append(val)
            except:
                pass
                
    return config
