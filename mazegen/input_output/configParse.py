from typing import Optional
from pydantic import BaseModel, model_validator, Field
from typing import Any


class CheckConfig(BaseModel):
    WIDTH: int = Field(..., gt=10, lt=350)
    HEIGHT: int = Field(..., gt=10, lt=120)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    ALGO: Optional[str] = "DFS"
    SEED: Optional[int] = None

    def enter_exit(self, x: int, y: int, i: int, j: int) -> None:
        if not ((0 == x or x == self.HEIGHT - 1
                or 0 == y or y == self.WIDTH - 1)
                and (0 == i or i == self.HEIGHT - 1
                or 0 == j or j == self.WIDTH - 1)
                and self.ENTRY != self.EXIT):
            raise ValueError("Error : wrong entry or exit value")

    @staticmethod
    def algo_check(algo: str | None) -> None:
        if algo not in ["DFS", "PRIM"]:
            raise ValueError("Error : wrong algo name")

    @model_validator(mode="after")
    def checker(self) -> "CheckConfig":
        x, y = self.ENTRY
        i, j = self.EXIT

        self.enter_exit(x, y, i, j)
        self.algo_check(self.ALGO)

        return self


class ConfigParse:
    def __init__(self, filepath: str) -> None:
        self.data: Any = {}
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

    def get_data(self) -> 'CheckConfig':
        with open(self.filepath, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                line_split = line.split("=")
                if len(line_split) < 2:
                    raise ValueError("Error: miss key or value")

                key, value = line_split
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

    def validation(self, dic_created: Any) -> bool:
        for k in self.KEYS:
            if k in ["ALGO", "SEED"]:
                continue
            if k not in dic_created:
                return False
        return True
