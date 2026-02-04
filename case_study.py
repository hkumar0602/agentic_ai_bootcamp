import json
from datetime import datetime, timedelta

# ------------------------------
# Knowledge Base (Example)
# ------------------------------
KNOWLEDGE_BASE = {
    "Account": "To reset your password, go to Settings -> Security -> Reset Password.",
    "Billing": "For billing issues, please check your subscription in the Billing portal.",
    "Bug": "We are aware of this bug. Please try clearing cache or restarting the app.",
    "Feature Request": "Thank you for your suggestion! Our product team reviews feature requests regularly.",
    "Technical Issue": "Our engineering team is investigating the technical issue. Please provide logs if available."
}

# ------------------------------
# Classification Functions
# ------------------------------
def classify_urgency(email_body: str) -> str:
    high_keywords = ["urgent", "immediately", "charged twice", "fails", "error", "crash"]
    medium_keywords = ["problem", "issue", "bug"]
    text = email_body.lower()
    if any(word in text for word in high_keywords):
        return "High"
    elif any(word in text for word in medium_keywords):
        return "Medium"
    else:
        return "Low"

def classify_topic(email_body: str) -> str:
    text = email_body.lower()
    if "password" in text or "account" in text:
        return "Account"
    elif "charge" in text or "billing" in text or "subscription" in text:
        return "Billing"
    elif "crash" in text or "bug" in text or "error" in text:
        return "Bug"
    elif "feature" in text or "add" in text:
        return "Feature Request"
    elif "api" in text or "technical" in text or "integration" in text:
        return "Technical Issue"
    else:
        return "Account"  # default

# ------------------------------
# Mock Response Generator
# ------------------------------
def generate_response(sender: str, topic: str, email_body: str) -> str:
    kb_answer = KNOWLEDGE_BASE.get(topic, "We are reviewing your query and will get back to you soon.")
    return f"Hi {sender},\n\n{kb_answer}\n\nBest regards,\nSupport Team"

# ------------------------------
# Escalation Logic
# ------------------------------
def should_escalate(urgency: str, topic: str) -> bool:
    if urgency == "High" or topic in ["Bug", "Technical Issue", "Feature Request"]:
        return True
    return False

# ------------------------------
# Follow-up Scheduler
# ------------------------------
def schedule_followup() -> str:
    followup_time = datetime.now() + timedelta(hours=24)
    return followup_time.strftime("%Y-%m-%d %H:%M:%S")

# ------------------------------
# Email Processor
# ------------------------------
def process_email(sender: str, subject: str, body: str) -> dict:
    urgency = classify_urgency(body)
    topic = classify_topic(body)
    response = generate_response(sender, topic, body)
    action = "Escalated to human agent" if should_escalate(urgency, topic) else "Auto-replied"
    follow_up = schedule_followup() if action == "Escalated to human agent" else None

    return {
        "sender": sender,
        "subject": subject,
        "body": body,
        "urgency": urgency,
        "topic": topic,
        "response": response,
        "action": action,
        "follow_up": follow_up
    }

# ------------------------------
# Interactive Session
# ------------------------------
def run_agent():
    print("=== Customer Support AI Agent ===")
    print("Type 'exit' to quit.\n")
    emails_processed = []

    while True:
        sender = input("Enter sender email: ").strip()
        if sender.lower() == "exit":
            break
        subject = input("Enter email subject: ").strip()
        if subject.lower() == "exit":
            break
        body = input("Enter email body: ").strip()
        if body.lower() == "exit":
            break

        output = process_email(sender, subject, body)
        emails_processed.append(output)

        print("\n--- AI Agent Output ---")
        print(json.dumps(output, indent=4))
        print("-----------------------\n")

    print("=== Session Ended ===")
    print("All emails processed:")
    print(json.dumps(emails_processed, indent=4))

# ------------------------------
# Run the Agent
# ------------------------------
if __name__ == "__main__":
    run_agent()