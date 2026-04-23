from agents.base_agent import BaseAgent

class SecurityAgent(BaseAgent):
    def run(self, code: str, filename: str) -> dict:
        system = """You are a security-focused code analysis agent. Analyze code for:
- SQL injection vulnerabilities
- Hardcoded passwords, API keys, or secrets in code
- Insecure use of eval() or exec()
- Path traversal vulnerabilities
- Unvalidated user input passed to system calls
- Insecure deserialization
- Missing authentication checks

Respond ONLY with a valid JSON object in this exact format, no markdown:
{"issues": [{"severity": "critical|high|medium|low", "message": "description", "line": 12, "agent": "security-agent"}]}"""

        user = f"Perform a security audit of this code from '{filename}':\n\n{code}"
        response = self.call_gemini(system, user)
        result = self.parse_json(response)
        for issue in result.get("issues", []):
            issue["agent"] = "security-agent"
        return result
