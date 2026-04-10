from pathlib import Path
from casebook import Casebook
from llm import ask_llm_next_action
from agent import SUBAgent


class ManagerAgent:
    def __init__(self):
        self.instructions = Path("prompts/manager.md").read_text()
        self.agents = {
            # "GraphAgent": SUBAgent("GraphAgent", "prompts/graph_agent.md"),
            # "AuthAgent": class SUBAgent("AuthAgent", "prompts/auth_agent.md"),
            "LivenessAgent": SUBAgent("CloneMachineAgent", "prompts/clone_machine_agent.md"),
            # "OperatorAgent": class SUBAgent("OperatorAgent", "prompts/operator_agent.md"),
        }

    def run(self, signal: dict):
        casebook = Casebook(signal=signal)
        casebook.step("Manager", "signal received")

        manager_history = []
        task = "Investigate this fraud signal by delegating only the required specialist agents step-by-step"

        print("ENTERING MANAGER LOOP")
        while True:
            next_action = ask_llm_next_action(
                self.instructions,
                task,
                signal,
                manager_history,
                self.agents
            )

            print("NEXT ACTION FOR MANAGER:  ", next_action)

            if next_action.upper() == "DONE":
                casebook.step("Manager", "manager llm marked case as complete")
                break

            if next_action not in self.agents:
                casebook.step("Manager", "invalid agent suggested by llm", {
                    "agent": next_action
                })
                manager_history.append({
                    "agent": next_action,
                    "status": "Invalid Agent",
                })
                continue

            casebook.step("Manager", f"delegating task to {next_action}", {
                "case_id": casebook.case_id,
                "task": task,
            })

            self.agents[next_action].run(
                casebook.case_id,
                signal,
                f"Investigate fraud signal deeply for {next_action}",
            )

            manager_history.append({
                "agent": next_action,
                "status": "completed",
            })

        casebook.step("Manager", "all manager tasks completed", {
            "history": manager_history
        })
        casebook.data["status"] = "COMPLETED"
        casebook.save()

        return casebook.data["case_id"]