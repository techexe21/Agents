import os
import requests
# from openai import OpenAI

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-4.1"

# Qwen3
Qwen_Model_1 = "nvidia/Qwen3-VL-235B-A22B-Instruct-FP8",
Qwen_Model_2 =  "/root/.cache/huggingface/hub/Qwen3-VL-235B-A22B-Thinking-FP8",
qwen_client = "http://10.10.112.24:31684/qwen/v1/chat/completions",

# gemma
# "model": "/root/.cache/huggingface/hub/gemma-3-27b-it",
# "http://10.10.112.24:31684/gemma/v1/chat/completions",


# nemotron:
# "model": "nvidia/nemotron-nano-12b-v2-vl"
# "http://10.10.112.24:31684/nemotron12b/v1/chat/completions",

def ask_llm_next_action(system_prompt: str, task: str, context: dict, history: list,helpers:list):
    print("NEW LLM REQUEST")
    payload = {
        "model": "nvidia/nemotron-nano-12b-v2-vl",
        "messages": [
            # {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": (
                    f"Task: {task}"
                    f"Instructions: {system_prompt}"
                    f"Context: {context}"
                    f"Previous steps: {history}"
                    f"Helper tools:{helpers}"
                    "Always prefer to use available tools or agents"
                    "If investigation is complete, reply exactly DONE."
                ),
            }
        ],
        "max_tokens": 128000,
        "stream": False
    }
    resp = requests.post(
        "http://10.10.112.24:31684/nemotron12b/v1/chat/completions",
        json=payload,
        headers={
            "accept": "application/json",
            "Content-Type": "application/json"
        }
    )
    print("LLM response: ", resp)
    response = resp.json()
    
    return response

# def ask_llm(system_prompt: str, task: str, context: dict):
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {
#                 "role": "user",
#                 "content": f"""Task: {task}
#                     Context: {context}
#                     Return only a Python list of agent names.""",
#             },
#         ],
#         temperature=0.2,
#     )

#     text = response.choices[0].message.content.strip()
#     return eval(text)


# def ask_llm_next_act(system_prompt: str, task: str, context: dict, history: list,helpers:list):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": (
                    f"Task: {task}"
                    f"Context: {context}"
                    f"Previous steps: {history}"
                    f"Helper tools:{helpers}"
                    "Always prefer to use available tools or agents"
                    "If investigation is complete, reply exactly DONE."
                ),
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content.strip()