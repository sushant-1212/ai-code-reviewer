from agents.base_agent import BaseAgent

class SynthesizerAgent(BaseAgent):
    def synthesize(self, validated: dict, optimized: dict) -> dict:
        return {
            "issues": validated.get("issues", []),
            "suggestions": optimized.get("suggestions", []),
            "tokens_used": validated.get("tokens_used", 0),
            "summary": {
                "total_issues": len(validated.get("issues", [])),
                "critical": sum(1 for i in validated.get("issues", []) if i.get("severity") == "critical"),
                "high": sum(1 for i in validated.get("issues", []) if i.get("severity") == "high"),
                "medium": sum(1 for i in validated.get("issues", []) if i.get("severity") == "medium"),
                "low": sum(1 for i in validated.get("issues", []) if i.get("severity") == "low"),
                "total_suggestions": len(optimized.get("suggestions", [])),
            }
        }
