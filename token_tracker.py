import json
import os

INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50


class TokenTracker:

    def __init__(self):
        self.prompt_tokens = 0
        self.completion_tokens = 0

    def add_usage(self, prompt, completion):
        self.prompt_tokens += prompt
        self.completion_tokens += completion

    def estimated_cost(self):
        input_cost = (self.prompt_tokens / 1_000_000) * INPUT_PRICE
        output_cost = (self.completion_tokens / 1_000_000) * OUTPUT_PRICE
        return round(input_cost + output_cost, 8)

    def save(self):
        os.makedirs("logs", exist_ok=True)

        result = {
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "estimated_cost_usd": self.estimated_cost()
        }

        with open("logs/session_log.json", "w") as f:
            json.dump(result, f, indent=4)

        return result