from typing import Optional
from pydantic import BaseModel, model_validator, Field, ValidationError

class CheckConfig(BaseModel):
    WIDTH: int = Field(..., gt= 10, lt=50)
    HEIGHT: int = Field(..., gt= 10, lt=50)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    ALGO: Optional[str] = "DFS"
    SEED: Optional[int] = None

    def enter_exit(self, x, y, i, j):
        if not (0 <= x < self.HEIGHT and 0 <= i < self.HEIGHT
                and 0 <= y < self.WIDTH and 0 <= j < self.WIDTH):
            raise ValueError("Error : wrong entry or exit value")
        
    @staticmethod
    def algo_check(algo):
        if algo not in ["DFS", "PRIM"]:
            raise ValueError("Error : wrong algo name")
    
    @staticmethod
    def check_size(width, height):
        if width < 10 or height < 10:
            raise ValueError("Error: size of the maze is too small")

    @model_validator(mode="after")
    def checker(self):
        x, y = self.ENTRY
        i, j = self.EXIT

        self.enter_exit(x,y,i,j)
        self.algo_check(self.ALGO)
        self.check_size(self.WIDTH, self.HEIGHT)
        
        return self

class ConfigParse:
    def __init__(self, filepath):
        self.data = {}
        self.filepath = filepath

    KEYS = { 
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "PERFECT",
        "OUTPUT_FILE",
        "SEED",
        "ALGO"
    }

    def parse(self):
        with open(self.filepath, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                line = line.split("=")
                if len(line) < 2:
                    raise ValueError("Error: miss key or value")
                
                key, value = line
                if key not in self.KEYS:
                    raise ValueError("Error : wrong key value")

                if key in self.data:
                    raise ValueError("Error: double same key")
                else:
                    if key in ["ENTRY", "EXIT"]:
                        values = value.split(",")
                        self.data[key] = (values[0].strip(), values[1].strip())
                    else:
                        self.data[key] = value


            if not self.validation(self.data):
                raise ValueError("Error: missing key")
            return CheckConfig(**self.data)
            

    def validation(self, dic_created,):
        for k in self.KEYS:
            if k in ["ALGO", "SEED"]:
                continue
            if k not in dic_created:
                return False
        return True

# def m():
#     try:
#         config = ConfigParse("config.txt")
#         data = config.parse()
#         print(data.ENTRY)
#     except ValidationError as e:
#         print(e)

# m()