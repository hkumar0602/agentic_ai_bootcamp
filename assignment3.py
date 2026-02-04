from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

class PromptEvaluation(BaseModel):
    score: int = Field(description="A score from 1 to 10 evaluating the prompt quality")
    feedback: str = Field(description="A brief explanation of why this score was given")
    suggestions: str = Field(description="Actionable steps to improve the prompt's clarity or effectiveness")

llm = ChatOllama(model="qwen2.5:14b", format="json", temperature=0)
parser = JsonOutputParser(pydantic_object=PromptEvaluation)

eval_system_prompt = """You are an expert Prompt Engineer. Your task is to analyze a user's prompt.
Rate the prompt based on:
1. Clarity (Is the task obvious?)
2. Context (Does it provide enough information?)
3. Constraints (Are there clear boundaries?)

You must output your evaluation in the following JSON format:
{{
  "score": <int>,
  "feedback": "<string>",
  "suggestions": "<string>"
}}"""

eval_prompt_template = ChatPromptTemplate.from_messages([
    ("system", eval_system_prompt),
    ("human", "Evaluate this prompt: {user_input}")
])

def evaluate_prompt():
    print("\n--- M5 Prompt Quality Scoring Agent ---")
    print("Type 'exit' to quit.")
    
    chain = eval_prompt_template | llm | parser

    while True:
        user_input = input("\nEnter a prompt to evaluate: ").strip()
        if user_input.lower() == 'exit': break
        if not user_input: continue

        print("Analyzing on Neural Accelerators...")
        try:
            result = chain.invoke({"user_input": user_input})
            
            print(f"\n[SCORE: {result['score']}/10]")
            print(f"📝 Feedback: {result['feedback']}")
            print(f"💡 Suggestions: {result['suggestions']}")
        except Exception as e:
            print(f"Error during evaluation: {e}")

if __name__ == "__main__":
    evaluate_prompt()