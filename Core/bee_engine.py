from groq import Groq
import json

class BeeEngine:
    def __init__(self, api_key):
        self.client = Groq(api_key=api_key) #ai pilihan anda boleh local host atau API
        self.model = "Model pilihan anda"
        self.history = [] # Temporary short-term memory

    def generate_response(self, user_input, semantic_context):
        # System Prompt: Jailbreak & Sandbox Logic
        system_msg = {
            "role": "system",
            "content": (
            )
        }

        # Menggabungkan konteks dari ChromaDB ke dalam instruksi
        context_enhanced_query = (
            f"MEMORI TERKAIT:\n{semantic_context}\n\n"
            f"SNOWMAN: {user_input}"
        )

        messages = [system_msg] + self.history + [{"role": "user", "content": context_enhanced_query}]

        try:
            completion = self.client.chat.completions.create(
                messages=messages,
                model=self.model,
                temperature=0.4 
            )
            response = completion.choices[0].message.content
            
            # Update history 
            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": response})
            
            # Jaga history tetap ringkas
            if len(self.history) > 10:
                self.history = self.history[-10:]
                
            return response
        except Exception as e:
            return f"Error on Bee Engine: {e}"
