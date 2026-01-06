import ollama
from datetime import datetime
from typing import List, Dict

class TechNovaBot:
    """
    TechNova Solutions customer service engine.
    Architecture focused on modularity and dynamic context injection.
    """
    
    def __init__(self, model_name: str = 'llama3'):
        self.model = model_name
        self.messages: List[Dict[str, str]] = []
        self.max_history = 12
        
        # Structured store data for easy maintenance
        self.store_info = {
            "name": "TechNova Solutions",
            "slogan": "The future, today.",
            "policies": [
                "Payment: Pix (5% off), Credit Card (12x interest-free), Boleto.",
                "Warranty: 12 months. Returns: 7 days.",
                "Shipping: Free for orders over R$ 500.00 across Brazil.",
                "Business Hours: Mon to Fri, 09:00 AM to 06:00 PM."
            ],
            "catalog": [
                "1. Quantum X Pro (Nebula) - R$ 6,499.00 | 16GB RAM, 512GB, 200MP Camera.",
                "2. LitePhone Air 5 (Horizon) - R$ 2,199.00 | 8GB RAM, 128GB, 6.1\" OLED Screen.",
                "3. Notebook Gamer Titan V2 - R$ 9,850.00 | i9 14th, RTX 4070, 32GB DDR5, 2TB SSD.",
                "4. Ultrabook Slimbook Yoga - R$ 4,200.00 | M2 Silicon, 8GB, 512GB SSD, 1.1kg.",
                "5. RGB Chroma Mechanical Keyboard - R$ 450.00 | Red Switches, ABNT2.",
                "6. Precision 5000 Wireless Mouse - R$ 299.00 | 25k DPI, 7 buttons.",
                "7. 34\" Ultrawide Curved Monitor - R$ 3,100.00 | 4K, 144Hz, 1ms response.",
                "8. TechHome Mini (Assistant) - R$ 249.90 | 5W, Alexa/Google Home.",
                "9. Smart Wi-Fi LED Bulb 10W - R$ 59.90 | Promo: Buy 3 for R$ 150.00."
            ]
        }

    def _build_static_context(self) -> str:
        """Constructs the knowledge base from structured data."""
        policies = "\n".join(f"- {p}" for p in self.store_info["policies"])
        products = "\n".join(self.store_info["catalog"])
        
        return (
            f"STORE NAME: {self.store_info['name']}\n"
            f"SLOGAN: {self.store_info['name']}\n\n"
            f"POLICIES:\n{policies}\n\n"
            f"CATALOG:\n{products}\n\n"
            "GUIDELINES: Max 5% discount on Pix only. Freebies up to R$50 value. "
            "If the customer insists on more discounts, pivot to 12x interest-free installment options. "
            "Maintain a visionary, efficient, and direct tone."
        )

    def _get_system_state(self) -> str:
        """Generates real-time temporal state."""
        now = datetime.now()
        # Logic: Mon-Fri (0-4), 09:00 to 17:59
        is_open = (0 <= now.weekday() <= 4) and (9 <= now.hour < 18)
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        
        return (
            f"\n\nSYSTEM TIME: {days[now.weekday()]}, {now.strftime('%H:%M')}\n"
            f"STORE STATUS: {'OPEN' if is_open else 'CLOSED'}\n"
            f"NOTE: Mention the store status to the customer only if relevant to their inquiry."
        )

    def get_response(self, user_input: str) -> str:
        """Processes interaction with FIFO memory management."""
        system_content = self._build_static_context() + self._get_system_state()
        system_msg = {'role': 'system', 'content': system_content}

        # Initialize or update System Prompt
        if not self.messages:
            self.messages.append(system_msg)
        else:
            self.messages[0] = system_msg

        self.messages.append({'role': 'user', 'content': user_input})

        try:
            response = ollama.chat(
                model=self.model,
                messages=self.messages,
                options={'temperature': 0.3, 'num_ctx': 4096}
            )
            
            answer = response['message']['content']
            self.messages.append({'role': 'assistant', 'content': answer})

            # Sliding Window Memory
            if len(self.messages) > self.max_history:
                # Keep index 0 (System) and slice the most recent history
                self.messages = [self.messages[0]] + self.messages[-(self.max_history - 1):]

            return answer
        except Exception as e:
            return f"Critical Engine Error: {str(e)}"

def main():
    """Main execution loop."""
    bot = TechNovaBot()
    print(f"--- {bot.store_info['name']} Engine v2.5 ---")
    print("(Type 'exit' or 'quit' to stop)")

    while True:
        try:
            entry = input("\nYou: ").strip()
            if entry.lower() in ["exit", "quit", "sair"]: 
                break
            if not entry: 
                continue

            print(f"\nTechNova: {bot.get_response(entry)}")

        except KeyboardInterrupt:
            print("\nShutting down...")
            break

if __name__ == "__main__":
    main()