from typing import Optional
from pydantic import BaseModel, model_validator, Field

class CheckConfig(BaseModel):
    WIDTH: int = Field(..., gt= 10, lt=50)
    HEIGHT: int = Field(..., gt= 10, lt=50)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    ALGO: Optional[str] = "DFS"
    SEED: Optional[int] = None

    model_validator("before")
    def checker(self):
        try:
            x, y = self.ENTRY
            i, j = self.EXIT
        except ValueError as e:
            raise ValueError("Error: wrong entry or exit values")
        rs = True
        if (x and i and y and j) >= 0:
            if (x or i) >= self.HEIGHT or (y or j) >= self.WIDTH:
                rs = False
        if rs:
            raise ValueError("Error : wrong entry or exit values")

        if self.ALGO not in ["DFS", "PRIM"]:
            raise ValueError("Error : wrong algo name")

class ConfigParse:
    def __init__(self, filepath):
        self.data = {}
        self.filepath = filepath
        self._parsed = False

    KEYS = [
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "PERFECT",
        "OUTPUT_FILE",
        "SEED",
        "ALGO"
    ]

    REWUIREMENETS = [
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "PERFECT",
        "OUTPUT_FILE",
    ]

    def parse(self):
        with open(self.filepath, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                info = {}
                line = line.split("=")
                if len(line) < 2:
                    raise ValueError("Error: miss key or value")
                
                key, value = line
                if key not in self.KEYS:
                    raise ValueError("Error : wrong key value")
                
                info[key] = value
            if not self.validation(info):
                raise ValueError("Error: missing key")
            
            data = CheckConfig(**info)

    def validation(self, dic_created,):
        for k in self.REWUIREMENETS.keys():
            if k not in dic_created:
                return False
        return True




