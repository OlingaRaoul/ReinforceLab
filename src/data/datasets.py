import argparse
from pathlib import Path
import pandas as pd




def preprocess(args):
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    # minimal example: create a tiny CSV
    df = pd.DataFrame({"x": range(10), "y": [i * 2 for i in range(10)]})
    df.to_csv(out / "toy.csv", index=False)
    print("wrote", out / "toy.csv")




if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=str, required=True)
    args = parser.parse_args()
    preprocess(args)