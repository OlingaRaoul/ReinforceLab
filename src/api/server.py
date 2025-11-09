from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import subprocess
import uuid


app = FastAPI()




class RunRequest(BaseModel):
    config: str




@app.post('/run')
def run_training(req: RunRequest, background_tasks: BackgroundTasks):
    run_id = str(uuid.uuid4())


    def _run():
        subprocess