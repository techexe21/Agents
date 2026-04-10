import json
import os
from uuid import uuid4
from datetime import datetime


class Casebook:
    def __init__(self, signal=None, case_id=None):
        os.makedirs("cases", exist_ok=True)

        self.case_id = case_id or f"CASE_{uuid4().hex[:8]}"
        self.path = f"cases/{self.case_id}.json"

        if case_id and os.path.exists(self.path):
            with open(self.path) as f:
                self.data = json.load(f)
        else:
            self.data = {
                "case_id": self.case_id,
                "signal": signal or {},
                "status": "OPEN",
                "steps": [],
                "tool_logs": [],
                "results": {}
            }
            self.save()

    def step(self, actor, message, data=None):
        self.data["steps"].append({
            "time": datetime.utcnow().isoformat(),
            "actor": actor,
            "message": message,
            "data": data or {}
        })
        self.save()

    def tool_log(self, log):
        self.data["tool_logs"].append(log)
        self.save()

    def save_result(self, agent_name, result):
        self.data["results"].setdefault(agent_name, []).append(result)
        self.save()

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)