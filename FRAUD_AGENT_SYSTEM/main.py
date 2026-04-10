from fastapi import FastAPI, Request
from manager import ManagerAgent

app = FastAPI()

@app.post("/signal")
async def receive_signal(request: Request):
    try:
        signal = await request.json()
        print(f"Received signal: {signal}", flush=True)
        manager = ManagerAgent()
        return manager.run(signal)
    except Error as e:
        print("Error: ", e)

@app.get("/health")
def health_check():
    return "I am Good"