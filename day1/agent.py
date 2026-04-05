import datetime

# Input handler
def get_input():
    return input("Enter your query: ")

# Decision logic
def decide_action(query):
    query = query.lower()

    if "calculate" in query:
        return "calculator"
    elif "date" in query:
        return "date"
    elif "hello" in query:
        return "greeting"
    else:
        return "unknown"

# Action execution
def execute_action(action, query):
    if action == "calculator":
        try:
            expression = query.replace("calculate", "")
            return eval(expression)
        except:
            return "Invalid calculation"

    elif action == "date":
        return datetime.datetime.now()

    elif action == "greeting":
        return "Hello! How can I help you?"

    else:
        return "Sorry, I don’t understand."

# Main
def run_agent():
    query = get_input()
    action = decide_action(query)
    result = execute_action(action, query)

    print("Output:", result)

run_agent()
