from agents.base_agent import BaseAgent

class OptimizerAgent(BaseAgent):
    def optimize(self, code: str, filename: str) -> dict:
        system = """You are a code optimization agent. Suggest improvements for:
- Time complexity (e.g. O(n²) that could be O(n log n))
- Space complexity improvements
- Readability and maintainability
- Pythonic rewrites of verbose patterns
- Opportunities to use built-in functions

Respond ONLY with a valid JSON object, no markdown:
{"suggestions": [{"message": "description of the improvement"}]}
Limit to top 3-5 most impactful suggestions."""

        user = f"Suggest optimizations for this code from '{filename}':\n\n{code}"
        response = self.call_gemini(system, user)
        return self.parse_json(response)
