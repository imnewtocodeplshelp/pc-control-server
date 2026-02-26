from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import os

app = FastAPI()

# Mailbox for commands and results
storage = {
    "pending_command": None,
    "last_result": "System initialized. Waiting for agent..."
}

class CommandRequest(BaseModel):
    command: str

# 1. THE DASHBOARD (Homepage)
@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    # This reads your index.html file and sends it to the browser
    if os.path.exists("index.html"):
        with open("index.html", "r") as f:
            return f.read()
    return "<h1>index.html not found!</h1>"

# 2. ENDPOINTS FOR DASHBOARD LOGIC
@app.post("/set-command")
def set_command(req: CommandRequest):
    storage["pending_command"] = req.command
    return {"status": "Queued"}

@app.get("/view-result")
def view_result():
    return {"result": storage["last_result"]}

# 3. ENDPOINTS FOR THE AGENT (Your PC)
@app.get("/get-task")
def get_task():
    cmd = storage["pending_command"]
    storage["pending_command"] = None 
    return {"command": cmd}

@app.post("/post-result")
async def post_result(request: Request):
    data = await request.body()
    storage["last_result"] = data.decode("utf-8")
    return {"status": "Received"}
