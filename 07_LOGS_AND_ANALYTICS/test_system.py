#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Test complet al sistemului AI"""

import os
import json
from datetime import datetime
from pathlib import Path

def test_directories():
    """Testează existența directoarelor"""
    required_dirs = [
        "00_CORE_SYSTEM",
        "01_KNOWLEDGE_BASE",
        "04_SYSTEM_INTELLIGENCE", 
        "05_API_INTEGRATIONS",
        "06_AUTOMATION_SCRIPTS",
        "07_LOGS_AND_ANALYTICS"
    ]
    
    results = {}
    for dir_name in required_dirs:
        exists = Path(dir_name).exists()
        results[f"Directory {dir_name}"] = {
            "success": exists,
            "message": "Directorul există" if exists else "Directorul lipsește"
        }
    
    return results

def test_files():
    """Testează existența fișierelor cheie"""
    required_files = [
        "config_api.py",
        "00_CORE_SYSTEM/supreme_ai_manager.py",
        "00_CORE_SYSTEM/start_gui.py",
        "06_AUTOMATION_SCRIPTS/system_scanner.py",
        "05_API_INTEGRATIONS/universal_connector.py"
    ]
    
    results = {}
    for file_path in required_files:
        exists = Path(file_path).exists()
        file_name = Path(file_path).name
        results[file_name] = {
            "success": exists,
            "message": "Fișierul există" if exists else "Fișierul nu există"
        }
    
    return results

def run_integration_test():
    """Test de integrare"""
    try:
        import sys
        sys.path.append(".")
        
        from config_api import APIKeys
        
        # Test AI Manager
        sys.path.append("00_CORE_SYSTEM")
        from supreme_ai_manager import SupremeAIManager
        
        manager = SupremeAIManager()
        test_prompt = manager.generate_prompt("Test task")
        
        return {
            "Integration Test": {
                "success": True,
                "message": "Toate componentele funcționează",
                "details": {"test_prompt_length": len(test_prompt)}
            }
        }
        
    except Exception as e:
        return {
            "Integration Test": {
                "success": False,
                "message": f"Eroare integrare: {str(e)}"
            }
        }

def main():
    """Rulează toate testele"""
    print("🧪 SISTEM AI - TESTARE COMPLETĂ")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Directory: {Path.cwd()}")
    
    all_results = {}
    
    # Test directoare
    print("\n🔍 TESTEZ STRUCTURA DIRECTORULUI")
    print("=" * 40)
    dir_results = test_directories()
    all_results.update(dir_results)
    
    for test, result in dir_results.items():
        status = "✅ PASS" if result["success"] else "❌ FAIL"
        print(f"{status} {test}: {result['message']}")
    
    # Test fișiere
    print("\n⚙️ TESTEZ FIȘIERELE PRINCIPALE")
    print("=" * 40)
    file_results = test_files()
    all_results.update(file_results)
    
    for test, result in file_results.items():
        status = "✅ PASS" if result["success"] else "❌ FAIL"
        print(f"{status} {test}: {result['message']}")
    
    # Test integrare
    print("\n🔗 TESTEZ INTEGRAREA COMPONENTELOR")
    print("=" * 40)
    integration_results = run_integration_test()
    all_results.update(integration_results)
    
    for test, result in integration_results.items():
        status = "✅ PASS" if result["success"] else "❌ FAIL"
        print(f"{status} {test}: {result['message']}")
    
    # Statistici finale
    total_tests = len(all_results)
    passed_tests = sum(1 for r in all_results.values() if r["success"])
    failed_tests = total_tests - passed_tests
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print("\n📊 SUMAR FINAL")
    print("=" * 30)
    print(f"✅ Teste reușite: {passed_tests}")
    print(f"❌ Teste eșuate: {failed_tests}")
    print(f"📈 Rata de succes: {success_rate:.1f}%")
    
    if success_rate >= 90:
        print("🎉 Sistemul funcționează excelent!")
    elif success_rate >= 70:
        print("✅ Sistemul funcționează bine")
    else:
        print("🚨 Sistemul are probleme majore")
    
    # Salvează rezultatele
    report_dir = Path("07_LOGS_AND_ANALYTICS/Test_Reports")
    report_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = report_dir / f"system_test_{timestamp}.json"
    
    final_report = {
        "timestamp": datetime.now().isoformat(),
        "tests": all_results,
        "summary": {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": f"{success_rate:.1f}%",
            "overall_status": "PASS" if success_rate >= 90 else "FAIL"
        }
    }
    
    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(final_report, f, indent=2, ensure_ascii=False)
    
    print(f"📄 Rezultate salvate: {report_file}")
    
    return success_rate >= 90

if __name__ == "__main__":
    main()