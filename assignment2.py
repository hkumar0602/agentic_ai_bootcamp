from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen2.5:14b", temperature=0)

ASSIGNMENTS = {
    "1": {
        "title": "Executive Summary Generator",
        "topic": "Financial report summarization",
        "system": "You are a Financial Analyst. Summarize quarterly reports into a 150-word executive summary. Include a metrics table (Revenue, EPS, Growth %) and a Risks/Opportunities section.",
        "guardrail": "Base all data strictly on provided text. If no financial data is found, refuse the request."
    },
    "2": {
        "title": "Client Email Draft",
        "topic": "Professional project emails",
        "system": "You are a Project Manager. Draft formal emails summarizing progress and requesting feedback. Use placeholders like [Client Name] and [Project Name]. Include a bulleted action item list.",
        "guardrail": "Maintain a professional tone. Do not include sensitive data not provided in context."
    },
    "3": {
        "title": "Policy Compliance Checker",
        "topic": "HR policy review",
        "system": "You are an HR Compliance Auditor. Review policies for gaps and ambiguity. Output ONLY a JSON object with keys: 'issues', 'severity', 'recommendations'.",
        "guardrail": "Do not invent legal rules. Cite specific policy references for every identified issue."
    },
    "4": {
        "title": "Meeting Minutes Summarizer",
        "topic": "Meeting transcript notes",
        "system": "You are a Meeting Assistant. Convert transcripts into Markdown with ## Decisions and ## Action Items. Include an owner, deadline, and confidence score for each action.",
        "guardrail": "Only include items explicitly mentioned in the transcript. Do not hallucinate deadlines."
    },
    "5": {
        "title": "Market Analysis Brief",
        "topic": "Market research analysis",
        "system": "You are a Market Research Analyst. Generate a SWOT analysis and highlight top 3 trends with citations. Output a JSON block followed by a brief narrative summary.",
        "guardrail": "Ensure all trends are supported by source documents. No fabricated market data allowed."
    }
}

def is_on_topic(user_input, topic):
    check_prompt = f"Does the following input relate to {topic}? Answer only YES or NO.\nInput: {user_input}"
    response = llm.invoke(check_prompt).content.strip().upper()
    return "YES" in response

def run_assignment():
    while True: # OUTER LOOP: Keeps the main menu alive
        print("\n--- Mac M5 Professional Assignment Suite ---")
        for k, v in ASSIGNMENTS.items(): 
            print(f"{k}. {v['title']}")
        print("q. Quit Program")
        
        choice = input("\nSelect Assignment (1-5 or q): ").strip().lower()
        
        if choice == 'q':
            print("Exiting program...")
            break
            
        if choice not in ASSIGNMENTS:
            print("Invalid choice, try again.")
            continue
        
        config = ASSIGNMENTS[choice]
        print(f"\n[Mode: {config['title']}] - Type 'exit' to go back to Menu.")

        while True: # INNER LOOP: Handles the specific chat session
            user_input = input(f"\n({config['topic']}) User: ").strip()
            
            if user_input.lower() == 'exit': 
                break # This breaks only the INNER loop, taking you back to the menu

            # Stage 1: Topic Guardrail
            if not is_on_topic(user_input, config['topic']):
                print(f"Assistant: I can help only with {config['topic']}.")
                continue

            # Stage 2: Task Execution
            prompt = f"SYSTEM: {config['system']}\nGUARDRAIL: {config['guardrail']}\nUSER: {user_input}"
            print("Generating...")
            response = llm.invoke(prompt)
            print(f"\nAssistant:\n{response.content}")

if __name__ == "__main__":
    run_assignment()