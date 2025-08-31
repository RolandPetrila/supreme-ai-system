#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Conector universal pentru AI-uri"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

try:
    from config_api import APIKeys
    print("✅ API Keys încărcate pentru conectori")
except ImportError:
    print("⚠️ config_api.py nu găsit pentru conectori")
    APIKeys = {}

class UniversalAIConnector:
    def __init__(self):
        self.api_keys = APIKeys
        print("🔗 Universal AI Connector inițializat")
    
    def connect_openai(self):
        if "OPENAI_API_KEY" in self.api_keys:
            print("✅ OpenAI connector gata")
            return True
        return False
    
    def connect_google(self):
        if "GOOGLE_API_KEY" in self.api_keys:
            print("✅ Google AI connector gata")
            return True
        return False
    
    def test_all_connections(self):
        print("🔍 Testez toate conexiunile...")
        results = {
            "openai": self.connect_openai(),
            "google": self.connect_google()
        }
        print(f"Rezultate conexiuni: {results}")
        return results

if __name__ == "__main__":
    connector = UniversalAIConnector()
    connector.test_all_connections()