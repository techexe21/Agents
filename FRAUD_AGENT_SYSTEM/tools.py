from datetime import datetime


def toolsWithMiddleware(casebook, actor, tool_name, payload):
    casebook.tool_log({
        "time": datetime.utcnow().isoformat(),
        "actor": actor,
        "tool": tool_name,
        "type": "request",
        "payload": payload
    })

    response = {
        "tool": tool_name,
        "status": "success",
        "data": f"dummy response from {tool_name}"
    }

    casebook.tool_log({
        "time": datetime.utcnow().isoformat(),
        "actor": actor,
        "tool": tool_name,
        "type": "response",
        "payload": response
    })

    return response