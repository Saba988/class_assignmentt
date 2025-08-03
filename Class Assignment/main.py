# main.py

import os
import time
from dotenv import load_dotenv
from pydantic import BaseModel
import google.generativeai as genai

# ----------------------------
# 🌐 Load Environment Variables
# ----------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise Exception("❌ Gemini API key not found. Please set GEMINI_API_KEY in your .env file.")

# ----------------------------
# 🤖 Configure Gemini
# ----------------------------
genai.configure(api_key=GEMINI_API_KEY)

def gemini_response(prompt: str) -> str:
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content(prompt)
    return response.text.strip()

# ----------------------------
# 🧠 User Context Model
# ----------------------------
class UserContext(BaseModel):
    name: str
    is_premium_user: bool
    issue_type: str = "general"

# ----------------------------
# 🔧 Tools
# ----------------------------
def refund(context: UserContext):
    if not context.is_premium_user:
        return "Refunds are only available for premium users."
    return f"✅ Refund processed for {context.name}."

def restart_service(context: UserContext):
    if context.issue_type != "technical":
        return "Service restart is only available for technical issues."
    return f"🔁 Service restarted for {context.name}."

# ----------------------------
# 🧠 Agent Base Class
# ----------------------------
class Agent:
    def __init__(self, name):
        self.name = name

    def run(self, query: str, context: UserContext):
        raise NotImplementedError

# ----------------------------
# 📊 Triage Agent
# ----------------------------
class TriageAgent(Agent):
    def __init__(self):
        super().__init__("TriageAgent")

    def run(self, query: str, context: UserContext):
        query_lower = query.lower()
        print(f"[TriageAgent] Routing the issue...")

        if "refund" in query_lower:
            context.issue_type = "billing"
            return BillingAgent().run(query, context)
        elif "restart" in query_lower or "not working" in query_lower or "error" in query_lower:
            context.issue_type = "technical"
            return TechAgent().run(query, context)
        else:
            context.issue_type = "general"
            return GeneralAgent().run(query, context)

# ----------------------------
# 💳 Billing Agent
# ----------------------------
class BillingAgent(Agent):
    def __init__(self):
        super().__init__("BillingAgent")

    def run(self, query: str, context: UserContext):
        print(f"[BillingAgent] Handling billing issue for {context.name}")
        if "refund" in query.lower():
            return refund(context)
        return gemini_response(f"You are a billing support agent. User asked: {query}")

# ----------------------------
# 🛠 Tech Agent
# ----------------------------
class TechAgent(Agent):
    def __init__(self):
        super().__init__("TechAgent")

    def run(self, query: str, context: UserContext):
        print(f"[TechAgent] Handling technical issue for {context.name}")
        if "restart" in query.lower():
            return restart_service(context)
        return gemini_response(f"You are a technical support agent. User asked: {query}")

# ----------------------------
# 💬 General Agent
# ----------------------------
class GeneralAgent(Agent):
    def __init__(self):
        super().__init__("GeneralAgent")

    def run(self, query: str, context: UserContext):
        print(f"[GeneralAgent] Handling general query for {context.name}")
        return gemini_response(f"You are a general support assistant. User asked: {query}")



# ----------------------------
# 🚫 Output Guardrail (Optional)
# ----------------------------
def output_guardrail(response: str):
    banned_phrases = ["sorry", "apologize"]
    for phrase in response.lower().split():
        if phrase in banned_phrases:
            return "[Guardrail] Apology statements are not allowed."
    return response

# ----------------------------
# 🎛 Main Console App
# ----------------------------
def main():
    print("🧠 Welcome to the Console Support Agent System (Gemini-Powered)")
    name = input("Enter your name: ")
    premium_input = input("Are you a premium user? (yes/no): ").lower().strip()
    is_premium_user = premium_input == "yes"

    context = UserContext(name=name, is_premium_user=is_premium_user)

    triage_agent = TriageAgent()

    while True:
        query = input("\n🗣️ Ask your question (or type 'exit'): ")
        if query.lower() == "exit":
            print("👋 Goodbye!")
            break

        print(f"\n[System] TriageAgent analyzing your query...")
        time.sleep(1)

        response = triage_agent.run(query, context)
        final_output = output_guardrail(response)
        print(f"\n🧾 Response: {final_output}")

if __name__ == "__main__":
    main()
