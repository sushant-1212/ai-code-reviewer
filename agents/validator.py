from agents.base_agent import BaseAgent

class ValidatorAgent(BaseAgent):
    def validate(self, agent_results: dict) -> dict:
        all_issues = []
        for agent_name, result in agent_results.items():
            all_issues.extend(result.get("issues", []))

        if not all_issues:
            return {"issues": [], "tokens_used": 0}

        issues_text = "\n".join(
            f"- [{i.get('severity')}] {i.get('message')} (from {i.get('agent')})"
            for i in all_issues
        )

        system = """You are a validation agent. Your job is to:
1. Remove duplicate issues (same problem reported by multiple agents)
2. Keep the highest severity version if duplicated
3. Assign a confidence score (0.0 to 1.0) to each issue
4. Return only genuine, non-duplicate issues

Respond ONLY with a valid JSON object, no markdown:
{"issues": [{"severity": "critical|high|medium|low", "message": "description", "line": 0, "agent": "agent-name", "confidence": 0.9}]}"""

        user = f"Deduplicate and validate these issues:\n\n{issues_text}"
        response = self.call_gemini(system, user)
        result = self.parse_json(response)
        result["tokens_used"] = len(issues_text) // 4
        return result
