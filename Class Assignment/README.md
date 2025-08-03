# 🎓 Console-Based Support Agent System (Gemini-Powered)

This project is a **console-based support system** that simulates a real customer service environment using **multi-agent architecture** powered by **Google's Gemini API**.


## 🚀 Features

- 🧠 Multi-Agent System (Triage + Billing + Tech + General)
- 🔁 Smart agent-to-agent handoff via triage logic
- 📦 Pydantic-based user context (name, premium status, issue type)
- 🔧 Custom tools:
  - `refund()` – only for premium users
  - `restart_service()` – only for technical issues
- ✅ Conditional logic for tool execution
- 💬 Gemini API used for intelligent responses
- 🚫 Output Guardrail: blocks apology phrases like “sorry” (optional bonus)



## 🗂️ Project Structure

