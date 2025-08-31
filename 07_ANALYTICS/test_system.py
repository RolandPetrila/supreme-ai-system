#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TEST SYSTEM - Script complet pentru testarea sistemului AI
Autor: AI System Generator
Data: 2025
Locație: test_system.py
"""

import sys
import os
import json
import asyncio
import time
from pathlib import Path
from datetime import datetime
import logging

# Configurare logging pentru teste
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Adaugă paths pentru import-uri
current_dir = Path(__file__).parent
sys.path.append(str(current_dir))
sys.path.append(str(current_dir / "00_CORE_SYSTEM"))
sys.path.append(str(current_dir / "05_API_INTEGRATIONS"))
sys.path.append(str(current_dir / "06_AUTOMATION_SCRIPTS"))

class SystemTester:
    """Tester complet pentru sistemul AI"""
    
    def __init__(self):
        self.base_path = current_dir
        self.test_results = {
            'timestamp': datetime.now().isoformat(),
            'tests': {},
            'summary': {}
        }
        self.passed_tests = 0
        self.failed_tests = 0
    
    def log_test(self, test_name: str, success: bool, message: str = "", details: dict = None):
        """Loghează rezultatul unui test"""
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {message}")
        
        if success:
            self.passed_tests += 1
        else:
            self.failed_tests += 1
        
        self.test_results['tests'][test_name] = {
            'success': success,
            'message': message,
            'details': details or {},
            'timestamp': datetime.now().isoformat()
        }
    
    def test_directory_structure(self):
        """Testează structura directorului"""
        
        print("\n🔍 TESTEZ STRUCTURA DIRECTORULUI")
        print("=" * 40)
        
        required_dirs = [
            "00_CORE_SYSTEM",
            "01_KNOWLEDGE_BASE", 
            "04_SYSTEM_INTELLIGENCE",
            "05_API_INTEGRATIONS",
            "06_AUTOMATION_SCRIPTS",
            "07_LOGS_AND_ANALYTICS"
        ]
        
        missing_dirs = []
        for dir_name in required_dirs:
            dir_path = self.base_path / dir_name
            if dir_path.exists():
                self.log_test(f"Directory {dir_name}", True, "Directorul există")
            else:
                self.log_test(f"Directory {dir_name}", False, "Directorul lipsește")
                missing_dirs.append(dir_name)
        
        if missing_dirs:
            self.log_test("Directory Structure", False, f"Lipsesc: {', '.join(missing_dirs)}")
        else:
            self.log_test("Directory Structure", True, "Toate directoarele necesare există")
    
    def test_config_files(self):
        """Testează fișierele de configurare"""
        
        print("\n⚙️ TESTEZ FIȘIERELE DE CONFIGURARE")
        print("=" * 40)
        
        # Test config_api.py
        config_path = self.base_path / "config_api.py"
        if config_path.exists():
            try:
                # Importă configurația
                sys.path.insert(0, str(self.base_path))
                import config_api
                
                # Verifică dacă API_KEYS există
                if hasattr(config_api, 'API_KEYS'):
                    api_keys = config_api.API_KEYS
                    configured_keys = [key for key, value in api_keys.items() if value]
                    
                    self.log_test("config_api.py", True, 
                                f"Găsit cu {len(configured_keys)} API keys configurate",
                                {'configured_keys': list(configured_keys)})
                else:
                    self.log_test("config_api.py", False, "API_KEYS nu este definit")
                    
            except Exception as e:
                self.log_test("config_api.py", False, f"Eroare import: {str(e)}")
        else:
            self.log_test("config_api.py", False, "Fișierul nu există")
    
    def test_core_scripts(self):
        """Testează scripturile principale"""
        
        print("\n🧠 TESTEZ SCRIPTURILE PRINCIPALE")
        print("=" * 40)
        
        # Test system_scanner.py
        scanner_path = self.base_path / "06_AUTOMATION_SCRIPTS" / "system_scanner.py"
        if scanner_path.exists():
            try:
                # Import și test basic
                sys.path.insert(0, str(scanner_path.parent))
                import system_scanner
                
                # Verifică clasa principală
                if hasattr(system_scanner, 'SystemScanner'):
                    scanner = system_scanner.SystemScanner()
                    self.log_test("SystemScanner Class", True, "Clasa poate fi instanțiată")
                    
                    # Test funcții individuale
                    try:
                        system_info = scanner.get_system_info()
                        self.log_test("SystemScanner.get_system_info", True, 
                                    f"Returnează {len(system_info)} câmpuri")
                    except Exception as e:
                        self.log_test("SystemScanner.get_system_info", False, str(e))
                        
                else:
                    self.log_test("SystemScanner Class", False, "Clasa nu există")
                    
            except Exception as e:
                self.log_test("system_scanner.py", False, f"Eroare import: {str(e)}")
        else:
            self.log_test("system_scanner.py", False, "Fișierul nu există")
        
        # Test supreme_ai_manager.py  
        manager_path = self.base_path / "00_CORE_SYSTEM" / "supreme_ai_manager.py"
        if manager_path.exists():
            try:
                sys.path.insert(0, str(manager_path.parent))
                import supreme_ai_manager
                
                if hasattr(supreme_ai_manager, 'SupremeAIManager'):
                    manager = supreme_ai_manager.SupremeAIManager()
                    self.log_test("SupremeAIManager Class", True, "Clasa poate fi instanțiată")
                    
                    # Test analiză tip proiect
                    try:
                        project_type, confidence = manager.analyze_project_type(
                            "Creează un script Python pentru automatizare"
                        )
                        self.log_test("SupremeAIManager.analyze_project_type", True,
                                    f"Detectat: {project_type} (confidence: {confidence:.2f})")
                    except Exception as e:
                        self.log_test("SupremeAIManager.analyze_project_type", False, str(e))
                        
                else:
                    self.log_test("SupremeAIManager Class", False, "Clasa nu există")
                    
            except Exception as e:
                self.log_test("supreme_ai_manager.py", False, f"Eroare import: {str(e)}")
        else:
            self.log_test("supreme_ai_manager.py", False, "Fișierul nu există")
    
    def test_knowledge_base(self):
        """Testează Knowledge Base"""
        
        print("\n📚 TESTEZ KNOWLEDGE BASE")
        print("=" * 40)
        
        kb_path = self.base_path / "01_KNOWLEDGE_BASE"
        
        # Verifică existența fișierelor JSON
        json_files = [
            "Platform_Capabilities/chatgpt_matrix.json",
            "Platform_Capabilities/claude_matrix.json",
            "Project_Templates/python_automation.yaml"
        ]
        
        for file_path in json_files:
            full_path = kb_path / file_path
            if full_path.exists():
                try:
                    if file_path.endswith('.json'):
                        with open(full_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                        self.log_test(f"KB File: {file_path}", True, 
                                    f"JSON valid cu {len(data)} câmpuri principale")
                    else:
                        # Pentru YAML, verifică doar existența
                        self.log_test(f"KB File: {file_path}", True, "Fișierul există")
                        
                except Exception as e:
                    self.log_test(f"KB File: {file_path}", False, f"Eroare parsing: {str(e)}")
            else:
                self.log_test(f"KB File: {file_path}", False, "Fișierul nu există")
    
    async def test_ai_integrations(self):
        """Testează integrările AI"""
        
        print("\n🤖 TESTEZ INTEGRĂRILE AI")
        print("=" * 40)
        
        # Test universal connector
        connector_path = self.base_path / "05_API_INTEGRATIONS" / "universal_connector.py"
        
        if connector_path.exists():
            try:
                sys.path.insert(0, str(connector_path.parent))
                import universal_connector
                
                if hasattr(universal_connector, 'UniversalAIConnector'):
                    connector = universal_connector.UniversalAIConnector()
                    
                    # Test provideri disponibili
                    available = connector.get_available_providers()
                    self.log_test("UniversalAIConnector.providers", True,
                                f"{len(available)} provideri disponibili: {available}")
                    
                    # Test health check doar dacă există provideri
                    if available:
                        try:
                            health = await connector.health_check()
                            healthy_count = health['healthy_providers']
                            total_count = health['total_providers']
                            
                            self.log_test("UniversalAIConnector.health_check", 
                                        healthy_count > 0,
                                        f"{healthy_count}/{total_count} provideri funcționali")
                        except Exception as e:
                            self.log_test("UniversalAIConnector.health_check", False, str(e))
                    else:
                        self.log_test("UniversalAIConnector.health_check", False, 
                                    "Nu sunt provideri configurați")
                        
                else:
                    self.log_test("UniversalAIConnector Class", False, "Clasa nu există")
                    
            except Exception as e:
                self.log_test("universal_connector.py", False, f"Eroare import: {str(e)}")
        else:
            self.log_test("universal_connector.py", False, "Fișierul nu există")
    
    def test_gui_availability(self):
        """Testează disponibilitatea GUI"""
        
        print("\n🖥️ TESTEZ GUI")
        print("=" * 40)
        
        gui_path = self.base_path / "00_CORE_SYSTEM" / "start_gui.py"
        
        if gui_path.exists():
            try:
                # Nu importăm GUI-ul în mod normal (ar putea crea fereastră)
                # Verificăm doar dacă fișierul poate fi parseat
                with open(gui_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Verifică pentru clase și funcții principale
                required_elements = [
                    "class SupremeAIGUI",
                    "def create_widgets",
                    "def generate_prompt",
                    "if __name__ == \"__main__\":"
                ]
                
                missing_elements = []
                for element in required_elements:
                    if element not in content:
                        missing_elements.append(element)
                
                if missing_elements:
                    self.log_test("GUI Structure", False, 
                                f"Lipsesc elemente: {', '.join(missing_elements)}")
                else:
                    self.log_test("GUI Structure", True, "Toate elementele GUI sunt prezente")
                    
                # Verifică import tkinter
                try:
                    import tkinter as tk
                    self.log_test("tkinter availability", True, "tkinter este disponibil")
                except ImportError:
                    self.log_test("tkinter availability", False, "tkinter nu este disponibil")
                    
            except Exception as e:
                self.log_test("start_gui.py", False, f"Eroare citire: {str(e)}")
        else:
            self.log_test("start_gui.py", False, "Fișierul nu există")
    
    def run_integration_test(self):
        """Testează integrarea componentelor"""
        
        print("\n🔗 TESTEZ INTEGRAREA COMPONENTELOR")
        print("=" * 40)
        
        try:
            # Import toate componentele principale
            sys.path.insert(0, str(self.base_path / "00_CORE_SYSTEM"))
            sys.path.insert(0, str(self.base_path / "06_AUTOMATION_SCRIPTS"))
            
            import supreme_ai_manager
            
            # Test workflow complet
            manager = supreme_ai_manager.SupremeAIManager()
            
            test_task = "Creează un script Python pentru procesarea fișierelor CSV"
            
            # Generează prompt optimizat
            result = manager.generate_supreme_prompt(
                task_description=test_task,
                target_ai="auto",
                complexity="medium"
            )
            
            # Verifică structura rezultatului
            required_keys = ['optimized_prompt', 'metadata', 'ai_analysis']
            missing_keys = [key for key in required_keys if key not in result]
            
            if missing_keys:
                self.log_test("Integration Test", False, 
                            f"Lipsesc chei în rezultat: {', '.join(missing_keys)}")
            else:
                # Verifică conținutul
                prompt_length = len(result['optimized_prompt'])
                ai_recommended = result['metadata'].get('target_ai', 'unknown')
                success_rate = result['metadata'].get('estimated_success_rate', '0%')
                
                self.log_test("Integration Test", True,
                            f"Workflow complet: {prompt_length} chars, AI: {ai_recommended}, SR: {success_rate}")
                            
        except Exception as e:
            self.log_test("Integration Test", False, f"Eroare workflow: {str(e)}")
    
    def save_test_results(self):
        """Salvează rezultatele testelor"""
        
        # Calculează sumar
        total_tests = self.passed_tests + self.failed_tests
        success_rate = (self.passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        self.test_results['summary'] = {
            'total_tests': total_tests,
            'passed_tests': self.passed_tests,
            'failed_tests': self.failed_tests,
            'success_rate': f"{success_rate:.1f}%",
            'overall_status': 'PASS' if self.failed_tests == 0 else 'FAIL'
        }
        
        # Salvează în fișier
        output_dir = self.base_path / "07_LOGS_AND_ANALYTICS" / "Test_Reports"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = output_dir / f"system_test_{timestamp}.json"
        
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.test_results, f, indent=2, ensure_ascii=False)
            
            print(f"\n📄 Rezultate salvate: {output_file}")
            return True
            
        except Exception as e:
            print(f"\n❌ Eroare la salvarea rezultatelor: {e}")
            return False
    
    async def run_all_tests(self):
        """Rulează toate testele"""
        
        print("🧪 SISTEM AI - TESTARE COMPLETĂ")
        print("=" * 60)
        print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Directory: {self.base_path}")
        
        # Rulează testele în ordine
        self.test_directory_structure()
        self.test_config_files()
        self.test_core_scripts()
        self.test_knowledge_base()
        await self.test_ai_integrations()
        self.test_gui_availability()
        self.run_integration_test()
        
        # Afișează sumar final
        print(f"\n📊 SUMAR FINAL")
        print("=" * 30)
        print(f"✅ Teste reușite: {self.passed_tests}")
        print(f"❌ Teste eșuate: {self.failed_tests}")
        
        total = self.passed_tests + self.failed_tests
        if total > 0:
            success_rate = (self.passed_tests / total) * 100
            print(f"📈 Rata de succes: {success_rate:.1f}%")
            
            if success_rate >= 80:
                print("🎉 SISTEMUL ESTE FUNCȚIONAL!")
            elif success_rate >= 60:
                print("⚠️  Sistemul are probleme minore")
            else:
                print("🚨 Sistemul are probleme majore")
        
        # Salvează rezultatele
        self.save_test_results()
        
        return self.failed_tests == 0


def quick_test():
    """Test rapid pentru verificări de bază"""
    
    print("⚡ TEST RAPID")
    print("=" * 20)
    
    base_path = Path(__file__).parent
    
    # Verificări esențiale
    checks = [
        ("config_api.py", base_path / "config_api.py"),
        ("supreme_ai_manager.py", base_path / "00_CORE_SYSTEM" / "supreme_ai_manager.py"),
        ("system_scanner.py", base_path / "06_AUTOMATION_SCRIPTS" / "system_scanner.py"),
        ("start_gui.py", base_path / "00_CORE_SYSTEM" / "start_gui.py"),
        ("universal_connector.py", base_path / "05_API_INTEGRATIONS" / "universal_connector.py")
    ]
    
    all_good = True
    for name, path in checks:
        if path.exists():
            print(f"✅ {name}")
        else:
            print(f"❌ {name}")
            all_good = False
    
    if all_good:
        print("\n🎉 Toate fișierele principale există!")
    else:
        print("\n⚠️  Unele fișiere lipsesc!")
    
    return all_good


async def main():
    """Funcția principală"""
    
    import argparse
    
    parser = argparse.ArgumentParser(description='Testare sistem AI complet')
    parser.add_argument('--quick', action='store_true', help='Rulează doar testul rapid')
    parser.add_argument('--verbose', action='store_true', help='Output detaliat')
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        if args.quick:
            success = quick_test()
            return 0 if success else 1
        else:
            tester = SystemTester()
            success = await tester.run_all_tests()
            return 0 if success else 1
            
    except KeyboardInterrupt:
        print("\n\n👋 Testare întreruptă de utilizator")
        return 1
    except Exception as e:
        print(f"\n❌ Eroare critică în testare: {e}")
        logger.error(f"Eroare critică: {e}")
        return 1


if __name__ == "__main__":
    exit(asyncio.run(main()))