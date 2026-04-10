from pathlib import Path
from llm import ask_llm_next_action
from tools import toolsWithMiddleware
from casebook import Casebook


class SUBAgent:
    def __init__(self, name: str, prompt_file: str):
        self.name = name
        self.prompt_file = prompt_file
        self.instructions = Path(prompt_file).read_text()
        self.AvailableTools=[]

    def run(self, case_id: str, signal: dict, task: str):
        casebook = Casebook(case_id=case_id)
        casebook.step(self.name, "started iterative llm loop", {"task": task})

        history = []

        while True:
            next_action = ask_llm_next_action(
                self.instructions,
                task,
                signal,
                history,
                self.AvailableTools
            )

            if next_action.upper() == "DONE":
                casebook.step(self.name, "llm marked task as complete")
                break

            result = toolsWithMiddleware(
                casebook,
                self.name,
                next_action,
                {
                    "task": task,
                    "signal": signal,
                    "case_id": case_id,
                    "history": history,
                },
            )

            history.append({
                "tool": next_action,
                "result": result,
            })

            casebook.save_result(self.name, result)

        casebook.step(self.name, "completed iterative llm loop")