import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

try:
    from supreme_ai_manager import SupremeAIManager
    ai_manager = SupremeAIManager()
except ImportError:
    ai_manager = None

class AISystemGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_gui()

    def setup_gui(self):
        self.root.title("Supreme AI System - Generare Prompturi")
        self.root.geometry("800x650")

        header = tk.Label(self.root, text="🤖 Supreme AI System", font=("Arial", 16, "bold"))
        header.pack(pady=10)

        tk.Label(self.root, text="Descrie task-ul tău:", font=("Arial", 12)).pack(pady=5)
        self.task_input = scrolledtext.ScrolledText(self.root, height=4, width=80)
        self.task_input.pack(pady=10)

        tk.Label(self.root, text="AI Target:", font=("Arial", 10)).pack()
        self.ai_target = ttk.Combobox(self.root, values=["Auto", "ChatGPT", "Gemini", "Perplexity", "Cursor", "DeepSeek", "Grok", "Claude", "Generic"])
        self.ai_target.set("Auto")
        self.ai_target.pack(pady=5)

        self.recommend_label = tk.Label(self.root, text="AI Recomandat: -", font=("Arial", 10, "italic"), fg="blue")
        self.recommend_label.pack(pady=5)

        generate_btn = tk.Button(self.root, text="GENEREAZĂ PROMPT", command=self.generate_prompt, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        generate_btn.pack(pady=15)

        tk.Label(self.root, text="Prompt generat:", font=("Arial", 12)).pack()
        self.output_text = scrolledtext.ScrolledText(self.root, height=15, width=80)
        self.output_text.pack(pady=10, fill=tk.BOTH, expand=True)

        copy_btn = tk.Button(self.root, text="COPIAZĂ PROMPT", command=self.copy_prompt, bg="#2196F3", fg="white")
        copy_btn.pack(pady=10)

        self.status = tk.Label(self.root, text="Sistem gata de utilizare ✅", fg="green", font=("Arial", 10))
        self.status.pack(pady=5)

    def generate_prompt(self):
        task = self.task_input.get("1.0", tk.END).strip()
        if not task:
            messagebox.showwarning("Atenție", "Te rog introdu un task!")
            return
        try:
            recommended_ai = "-"
            if ai_manager:
                recommended_ai = ai_manager.recommend_ai(task)
                prompt = ai_manager.generate_prompt(task)
            else:
                prompt = f"PROMPT GENERAT:

Task: {task}
AI Target: {self.ai_target.get()}
AI Recomandat: {recommended_ai}
Context: Windows 10
Output: Soluție completă"
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", prompt)
            self.recommend_label.config(text=f"AI Recomandat: {recommended_ai}")
            self.status.config(text="Prompt generat cu succes ✅", fg="green")
        except Exception as e:
            messagebox.showerror("Eroare", f"Eroare la generarea promptului: {e}")

    def copy_prompt(self):
        prompt = self.output_text.get("1.0", tk.END).strip()
        if prompt:
            self.root.clipboard_clear()
            self.root.clipboard_append(prompt)
            self.status.config(text="Prompt copiat în clipboard ✅", fg="blue")
        else:
            messagebox.showwarning("Atenție", "Nu există prompt de copiat!")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = AISystemGUI()
        app.run()
    except Exception as e:
        print(f"Eroare GUI: {e}")
        input("Apasă Enter pentru ieșire...")
