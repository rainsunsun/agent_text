from fastapi import FastAPI
from pydantic import BaseModel
from main import ScriptState, app as graph_app
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class ScriptRequest(BaseModel):
    theme: str
    difficulty: str = "medium"

@app.post("/generate_script")
def generate_script(request: ScriptRequest):
    state = ScriptState(theme=request.theme, difficulty=request.difficulty)
    result = graph_app.invoke(state)
    return {
        "theme": result.theme,
        "background": result.background,
        "characters": result.characters,
        "clues": result.clues,
        "plot_twists": result.plot_twists,
        "player_interactions": result.player_interactions,
        "ending": result.ending
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)