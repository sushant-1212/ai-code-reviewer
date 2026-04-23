import concurrent.futures
from agents.static_analyzer import StaticAnalyzerAgent
from agents.semantic_agent import SemanticAgent
from agents.security_agent import SecurityAgent
from agents.validator import ValidatorAgent
from agents.optimizer import OptimizerAgent
from agents.synthesizer import SynthesizerAgent

class Orchestrator:
    def __init__(self, api_key: str, verbose: bool = False):
        self.api_key = api_key
        self.verbose = verbose

    def log(self, msg):
        if self.verbose:
            print(f"  [Orchestrator] {msg}")

    def run(self, code: str, filename: str) -> dict:
        self.log("Starting pipeline...")

        print("  Running agents in parallel...", end=" ", flush=True)

        agents = {
            "static":   StaticAnalyzerAgent(self.api_key),
            "semantic": SemanticAgent(self.api_key),
            "security": SecurityAgent(self.api_key),
        }

        results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futures = {
                executor.submit(self._run_with_retry, agent, code, filename): name
                for name, agent in agents.items()
            }
            for future in concurrent.futures.as_completed(futures):
                name = futures[future]
                try:
                    results[name] = future.result()
                    print(f"{name}...", end=" ", flush=True)
                except Exception as e:
                    self.log(f"Agent '{name}' failed: {e}")
                    results[name] = {"issues": []}

        print("done.")

        print("  Validating findings...", end=" ", flush=True)
        validator = ValidatorAgent(self.api_key)
        validated = validator.validate(results)
        print("done.")

        print("  Generating optimizations...", end=" ", flush=True)
        optimizer = OptimizerAgent(self.api_key)
        optimized = optimizer.optimize(code, filename)
        print("done.")

        print("  Synthesizing report...", end=" ", flush=True)
        synthesizer = SynthesizerAgent(self.api_key)
        report = synthesizer.synthesize(validated, optimized)
        print("done.")

        return report

    def _run_with_retry(self, agent, code: str, filename: str, max_retries: int = 3):
        for attempt in range(max_retries):
            try:
                return agent.run(code, filename)
            except Exception as e:
                self.log(f"Attempt {attempt+1} failed: {e}")
                if attempt == max_retries - 1:
                    raise
        return {"issues": []}
