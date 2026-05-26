from fastapi import FastAPI
from agent import Agent06
app = FastAPI(title="Mental-Health-Journal")
agent = Agent06()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
