
import os
import shutil
import subprocess
from pathlib import Path

# Contenutul complet al config_api.py cu cheile corecte
config_api_content = """# API Keys generate automat pentru sistemul AI

APIKeys = {

"OPENAI_API_KEY": "sk-proj-6RehdkNH3cpob3PJuDJWBj9j3sNz6KqqmhPCxraxWryAcVhw4-RWRm67AKojSiDQKi9ZTx91JT3BlbkFJC0HX6p4gg0Ttk_SpBTleLfCEl5IiLxPydn7bKsjhaIZXKLDG5q8OsfHAilFd9A6zS1Ud9OvPMA",

"GOOGLE_API_KEY": "AIzaSyCovwLRs6fd4pQA5XTrFb6c4dwtn9qkfOY",

"PERPLEXITY_API_KEY": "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",

"CURSOR_API_KEY": "key_daee4f48727022f64295aad7526f06482a30309294d28f361af20a9613f1a23c"
}
"""

# Lista fișierelor care trebuie să existe în structură
required_files = [
    "config_api.py",
    os.path.join("00_CORE_SYSTEM", "supreme_ai_manager.py"),
    os.path.join("00_CORE_SYSTEM", "start_gui.py"),
    os.path.join("06_AUTOMATION_SCRIPTS", "system_scanner.py"),
    os.path.join("05_API_INTEGRATIONS", "universal_connector.py"),
    os.path.join("07_ANALYTICS", "test_system.py")
]

# Lista fișierelor care nu sunt necesare și trebuie șterse dacă există
unnecessary_files = [
    "install_system.py",
    "install_system_old.py",
    "README.md",
    "old_config.py"
]

# Functie pentru restaurarea config_api.py

def restore_config():
    with open("config_api.py", "w", encoding="utf-8") as f:
        f.write(config_api_content)
    print("✅ config_api.py a fost restaurat cu succes.")

# Funcție pentru instalarea pachetelor din emailuri anterioare

def install_requirements():
    packages = [
        "openai", "anthropic", "google-generativeai", "schedule", "psutil", "requests", "aiohttp", "pathlib", "tqdm", "pyyaml", "click",
        "pandas", "openpyxl", "PyPDF2", "python-docx", "selenium", "beautifulsoup4", "scrapy", "playwright",
        "httpx", "fastapi", "uvicorn", "sqlalchemy", "psycopg2-binary", "pymongo", "redis", "celery", "apscheduler",
        "pytest", "pytest-cov", "pytest-mock", "factory-boy"
    ]
    print("🔄 Încep instalarea pachetelor necesare...")
    subprocess.check_call(["python", "-m", "pip", "install"] + packages)
    print("✅ Toate pachetele au fost instalate cu succes.")

# Funcție pentru ștergerea fișierelor inutile

def clean_unnecessary_files():
    for file in unnecessary_files:
        path = Path(file)
        if path.exists():
            if path.is_file():
                path.unlink()
                print(f"🗑️ Șters fișierul inutil: {file}")
            elif path.is_dir():
                shutil.rmtree(path)
                print(f"🗑️ Șters directorul inutil: {file}")

# Funcție pentru verificarea existenței fișierelor necesare

def check_required_files():
    missing = []
    for file in required_files:
        if not Path(file).exists():
            missing.append(file)
    if missing:
        print("⚠️ Lipsesc următoarele fișiere sau directoare necesare:")
        for f in missing:
            print(f" - {f}")
        return False
    print("✅ Toate fișierele necesare sunt prezente.")
    return True

# Funcție pentru rularea testului sistemului

def run_system_test():
    print("▶️ Rulez testul sistemului...")
    subprocess.run(["python", os.path.join("07_ANALYTICS", "test_system.py")])

# Funcție pentru pornirea GUI

def launch_gui():
    print("▶️ Pornesc interfața GUI...")
    subprocess.Popen(["python", os.path.join("00_CORE_SYSTEM", "start_gui.py")])

# Script principal

if __name__ == "__main__":
    restore_config()
    install_requirements()
    clean_unnecessary_files()
    if check_required_files():
        run_system_test()
        launch_gui()
    else:
        print("⚠️ Întrerup execuția din cauza lipsei unor fișiere!")

