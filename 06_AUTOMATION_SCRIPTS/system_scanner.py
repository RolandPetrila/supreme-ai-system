#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Scanner automat de sistem"""

import platform
import json
from datetime import datetime
from pathlib import Path

def scan_system():
    """Scanează sistemul și returnează informații"""
    
    system_info = {
        "timestamp": datetime.now().isoformat(),
        "os": platform.system(),
        "version": platform.version(),
        "machine": platform.machine(),
        "python_version": platform.python_version()
    }
    
    # Salvează scanarea
    output_dir = Path("04_SYSTEM_INTELLIGENCE")
    output_dir.mkdir(exist_ok=True)
    
    output_file = output_dir / "system_scan.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(system_info, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Scanare sistem completă: {output_file}")
    return system_info

if __name__ == "__main__":
    scan_system()