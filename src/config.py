from pathlib import Path
from pydantic import BaseModel
from typing import Any, Dict
import yaml


class Config(BaseModel):
    raw: Dict[str, Any]


    @classmethod
    def load(cls, path: str):
        p = Path(path)
        with p.open() as f:
            data = yaml.safe_load(f)
        return cls(raw=data)