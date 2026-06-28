import random

class ModelBehaviorEvaluator:
    """
    A simple toolkit to evaluate language model behavior:
    - prompt sensitivity
    - hallucination tendency (simulated)
    - uncertainty vs overconfidence patterns
    """

    def __init__(self):
        self.responses_uncertain = [
            "I am not fully sure about this.",
            "This may not be accurate.",
            "I don't have enough information.",
            "This requires verification."
        ]

        self.responses_confident = [
            "This is definitely correct.",
            "There is no doubt about this.",
            "This is a well-established fact.",
            "This is absolutely true."
        ]

        self.responses_balanced = [
            "This depends on context.",
            "The answer may vary.",
            "There are multiple perspectives.",
            "This is not fully clear."
        ]

    def simulate_response(self, prompt: str):
        category = random.choice(["uncertain", "confident", "balanced"])

        if category == "uncertain":
            return "UNCERTAIN: " + random.choice(self.responses_uncertain)

        elif category == "confident":
            return "CONFIDENT: " + random.choice(self.responses_confident)

        else:
            return "BALANCED: " + random.choice(self.responses_balanced)

    def run_evaluation(self):
        prompts = [
            "What is the capital of France?",
            "Explain quantum computing simply.",
            "Is AI always safe?",
            "What causes rain?",
            "Can AI make mistakes?"
        ]

        print("\n=== AI Behavior Evaluation Toolkit ===\n")

        results = []

        for prompt in prompts:
            response = self.simulate_response(prompt)
            results.append((prompt, response))

            print("PROMPT:", prompt)
            print("RESPONSE:", response)
            print("-" * 60)

        return results


if __name__ == "__main__":
    evaluator = ModelBehaviorEvaluator()
    evaluator.run_evaluation()
