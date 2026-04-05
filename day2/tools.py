import datetime

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error in calculation"

def get_date():
    return datetime.datetime.now()

def summarize(text):
    return text[:50] + "..."
