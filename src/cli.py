import typer
from typer import Option
import subprocess


app = typer.Typer()




@app.command()
def init(name: str = Option(..., help="experiment name")):
    """Initialize a new experiment folder"""
    subprocess.run(["mkdir", "-p", f"experiments/{name}"])
    subprocess.run(["touch", f"experiments/{name}/README.md"])
    print("Initialized experiment:", name)




@app.command()
def run(config: str = Option(..., help="path to config yaml")):
    """Run training using a config file"""
    subprocess.run(["python", "-m", "src.training.train_rl", "--config", config])




@app.command()
def analyze(exp_id: str):
    """Placeholder to collect/analyze results"""
    print("Analysis for", exp_id)




if __name__ == '__main__':
    app()