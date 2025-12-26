from agent.tools import calculate, answer_question

class SimpleAgent:

    def think(self, user_input: str):
        # Decide what action to take
        if any(char.isdigit() for char in user_input):
            return "calculate"
        else:
            return "answer"

    def act(self, decision: str, user_input: str):
        if decision == "calculate":
            return calculate(user_input)
        else:
            return answer_question(user_input)

    def run(self, user_input: str):
        decision = self.think(user_input)
        result = self.act(decision, user_input)
        return decision, result
