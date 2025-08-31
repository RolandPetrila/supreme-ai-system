class SupremeAIManager:
    def __init__(self):
        self.api_keys = None

    def generate_prompt(self, task_description):
        # Logica recomandării AI
        recommended_ai = self.recommend_ai(task_description)
        prompt = f"Task: {task_description}
AI Recomandat: {recommended_ai}
Cod Python generat cu detalii."
        return prompt

    def recommend_ai(self, task_description):
        # Exemplu simplu bazat pe cuvinte cheie
        ai_list = ["ChatGPT", "Gemini", "Perplexity", "Cursor", "DeepSeek", "Grok", "Claude", "Generic"]
        keyword_map = {
            "script": "Cursor",
            "automatizare": "Cursor",
            "analiză": "Claude",
            "cercetare": "Perplexity",
            "generare": "ChatGPT",
            "default": "Generic"
        }
        for keyword, ai in keyword_map.items():
            if keyword in task_description.lower():
                return ai
        return "Generic"

