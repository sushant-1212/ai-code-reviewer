from agents.base_agent import BaseAgent

class SemanticAgent(BaseAgent):
    def run(self, code: str, filename: str) -> dict:
        system = """You are a semantic code analysis agent. Analyze code for:
- Logic bugs and incorrect conditions
- Missing null/None/edge case handling
- Off-by-one errors in loops
- Incorrect algorithm implementation
- Functions that don't do what their name implies
- Missing input validation

Respond ONLY with a valid JSON object in this exact format, no markdown:
{"issues": [{"severity": "critical|high|medium|low", "message": "description", "line": 12, "agent": "semantic-agent"}]}"""

        user = f"Analyze the logic and semantics of this code from '{filename}':\n\n{code}"
        response = self.call_gemini(system, user)
        result = self.parse_json(response)
        for issue in result.get("issues", []):
            issue["agent"] = "semantic-agent"
        return result
