"""Configuration parsing module for maze settings.

This module handles reading and validating maze configuration
from files using Pydantic for data validation.
"""

from typing import Optional
from pydantic import BaseModel, model_validator, Field
from typing import Any


class CheckConfig(BaseModel):
    """Pydantic model for maze configuration validation.

    Validates maze parameters including dimensions, entry/exit points,
    and algorithm selection.

    Attributes:
        WIDTH: Maze width (columns), must be between 10 and 350.
        HEIGHT: Maze height (rows), must be between 10 and 120.
        ENTRY: Entry point coordinates as (row, column) tuple.
        EXIT: Exit point coordinates as (row, column) tuple.
        OUTPUT_FILE: Path for the output maze file.
        PERFECT: If True, generates a perfect maze with no loops.
        ALGO: Algorithm to use for generation ("DFS" or "PRIM").
        SEED: Optional random seed for reproducible generation.
    """

    WIDTH: int = Field(..., gt=10, lt=350)
    HEIGHT: int = Field(..., gt=10, lt=120)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool
    ALGO: Optional[str] = "DFS"
    SEED: Optional[int] = None

    def enter_exit(self, x: int, y: int, i: int, j: int) -> None:
        """Validate entry and exit positions.

        Ensures entry and exit are on the maze border and not the same.

        Args:
            x: Entry row coordinate.
            y: Entry column coordinate.
            i: Exit row coordinate.
            j: Exit column coordinate.

        Raises:
            ValueError: If entry/exit positions are invalid.
        """
        if not ((x >= 0 and y >= 0 and i >= 0 and j >= 0)
                and (0 == x or x == self.HEIGHT - 1
                or 0 == y or y == self.WIDTH - 1)
                and (0 == i or i == self.HEIGHT - 1
                or 0 == j or j == self.WIDTH - 1)
                and self.ENTRY != self.EXIT):
            raise ValueError("Error : wrong entry or exit value")

    @staticmethod
    def algo_check(algo: str | None) -> None:
        """Validate the algorithm name.

        Args:
            algo: Algorithm name to validate.

        Raises:
            ValueError: If algorithm is not "DFS" or "PRIM".
        """
        if algo not in ["DFS", "PRIM"]:
            raise ValueError("Error : wrong algo name")

    @model_validator(mode="after")
    def checker(self) -> "CheckConfig":
        """Perform post-validation checks on the configuration.

        Returns:
            The validated CheckConfig instance.

        Raises:
            ValueError: If validation fails.
        """
        x, y = self.ENTRY
        i, j = self.EXIT

        self.enter_exit(x, y, i, j)
        self.algo_check(self.ALGO)

        return self


class ConfigParse:
    """Parser for maze configuration files.

    Reads configuration from a file and validates it against
    the CheckConfig schema.

    Attributes:
        data: Dictionary storing parsed configuration values.
        filepath: Path to the configuration file.
    """

    def __init__(self, filepath: str) -> None:
        """Initialize the configuration parser.

        Args:
            filepath: Path to the configuration file to parse.
        """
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
        """Parse and validate the configuration file.

        Returns:
            A validated CheckConfig object with maze settings.

        Raises:
            ValueError: If configuration is invalid or incomplete.
        """
        with open(self.filepath, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                line_split = line.split("=")
                if len(line_split) < 2:
                    raise ValueError("Error: miss key or value")

                key, value = line_split
                if key.upper() not in self.KEYS:
                    raise ValueError("Error : wrong key value")

                if key.upper() in self.data:
                    raise ValueError("Error: double same key")
                else:
                    if key.upper() in ["ENTRY", "EXIT"]:
                        values = value.split(",")
                        key = key.upper()
                        self.data[key] = (values[0].strip(), values[1].strip())
                    else:
                        key = key.upper()
                        self.data[key] = value

            if not self.validation(self.data):
                raise ValueError("Error: missing key")
            return CheckConfig(**self.data)

    def validation(self, dic_created: Any) -> bool:
        """Validate that all required keys are present.

        Args:
            dic_created: Dictionary of parsed configuration values.

        Returns:
            True if all required keys are present, False otherwise.
        """
        for k in self.KEYS:
            if k in ["ALGO", "SEED"]:
                continue
            if k not in dic_created:
                return False
        return True
