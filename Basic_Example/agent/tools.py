def calculate(expression: str):
    try:
        return eval(expression)
    except Exception:
        return "Invalid calculation"


def answer_question(question: str):
    return f"I am thinking about: {question}"
