from tools import calculator, get_date, summarize

# Simulated LLM decision
def llm_decision(query):
    query = query.lower()

    if "add" in query or "calculate" in query:
        return "calculator"
    elif "date" in query:
        return "date"
    elif "summarize" in query:
        return "summarize"
    else:
        return "unknown"

def run_agent():
    query = input("Enter query: ")

    print("Input:", query)

    tool = llm_decision(query)
    print("Chosen Tool:", tool)

    if tool == "calculator":
        expression = query.replace("calculate", "")
        result = calculator(expression)

    elif tool == "date":
        result = get_date()

    elif tool == "summarize":
        text = query.replace("summarize", "")
        result = summarize(text)

    else:
        result = "Unknown request"

    print("Output:", result)

run_agent()
