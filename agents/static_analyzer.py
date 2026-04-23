from agents.base_agent import BaseAgent

class StaticAnalyzerAgent(BaseAgent):
    def run(self, code: str, filename: str) -> dict:
        system = """You are a static code analysis agent. Analyze code for:
- Syntax errors and undefined variables
- Type mismatches and incorrect function calls
- Dead code, unused imports, unreachable blocks
- Naming convention violations
- Missing error handling on file/network operations

Respond ONLY with a valid JSON object in this exact format, no markdown:
{"issues": [{"severity": "critical|high|medium|low", "message": "description", "line": 12, "agent": "static-analyzer"}]}"""

        user = f"Analyze this code from file '{filename}':\n\n{code}"
        response = self.call_gemini(system, user)
        result = self.parse_json(response)
        for issue in result.get("issues", []):
            issue["agent"] = "static-analyzer"
        return result
