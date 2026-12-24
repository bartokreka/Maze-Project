from __future__ import annotations
from typing import Any, Dict, Tuple


class ConfigParser:
    REQUIRED_KEYS = {
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "PERFECT",
        "OUTPUT_FILE",
    }

    OPTIONAL_KEYS = {
        "SOLVER",
        "SEED",
        "ALGORITHM",
        "SHOW_PATH",
    }

    ALLOWED_KEYS = REQUIRED_KEYS | OPTIONAL_KEYS

    DEFAULT_SEED = 42
    DEFAULT_ALGORITHM = "DFS"

    VALID_ALGORITHMS = {"DFS", "KRUSKAL"}

    VALID_SOLVERS = {"bfs", "hands_on_wall"}

    def __init__(self, data: Dict[str, Any]) -> None:
        self._data = data

    @classmethod
    def from_file(cls, filename: str) -> "ConfigParser":
        raw = cls._parse_file(filename)
        validated = cls._validate(raw)
        return cls(validated)

    @staticmethod
    def _parse_file(filename: str) -> Dict[str, str]:
        config: Dict[str, str] = {}

        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line_no, raw_line in enumerate(f, start=1):
                    line = raw_line.strip()

                    # Ignore empty lines and full-line comments
                    if not line or line.startswith("#"):
                        continue

                    # Remove inline comments
                    if "#" in line:
                        line = line.split("#", 1)[0].strip()

                    # Must contain exactly one '='
                    if line.count("=") != 1:
                        raise ValueError(
                            f"Line {line_no}: invalid KEY=VALUE pair -> '{line}'"  # noqa: E501
                        )

                    key, value = line.split("=")
                    key = key.strip().upper()
                    value = value.strip()

                    if not key:
                        raise ValueError(f"Line {line_no}: empty key")

                    if key not in ConfigParser.ALLOWED_KEYS:
                        # Ignore unknown key value pairs
                        continue

                    if value == "":
                        raise ValueError(
                            f"Line {line_no}: missing value for key '{key}'"
                        )

                    config[key] = value

        except ValueError as e:
            raise ValueError(str(e)) from e

        return config

    @classmethod
    def _validate(cls, data: Dict[str, str]) -> Dict[str, Any]:
        validated: Dict[str, Any] = {
            "SEED": cls.DEFAULT_SEED,
            "ALGORITHM": cls.DEFAULT_ALGORITHM,
            "SHOW_PATH": False,
        }

        # Required fields
        missing = cls.REQUIRED_KEYS - data.keys()
        if missing:
            raise ValueError(f"Missing required keys: {missing}")

        for key, value in data.items():
            if key in {"WIDTH", "HEIGHT"}:
                validated[key] = cls._parse_positive_int(key, value)

            elif key in {"ENTRY", "EXIT"}:
                validated[key] = cls._parse_coordinate(key, value)

            elif key in {"PERFECT", "SHOW_PATH"}:
                validated[key] = cls._parse_bool(key, value)

            elif key == "OUTPUT_FILE":
                validated[key] = value

            elif key == "SOLVER":
                if value not in cls.VALID_SOLVERS:
                    raise ValueError(
                        f"SOLVER must be one of the following algorithms {cls.VALID_SOLVERS}"  # noqa: E501
                    )
                validated[key] = value

            elif key == "ALGORITHM":
                if value.upper() not in cls.VALID_ALGORITHMS:
                    raise ValueError(
                        f"ALGORITHM must be one of the following algorithms {cls.VALID_ALGORITHMS}"  # noqa: E501
                    )
                validated[key] = value.upper()

            elif key == "SEED":
                try:
                    validated[key] = int(value)
                except ValueError:
                    raise ValueError("SEED must be an integer")

        return validated

    @staticmethod
    def _parse_positive_int(key: str, value: str) -> int:
        try:
            num = int(value)
        except ValueError:
            raise ValueError(f"{key} must be an integer")

        if num < 0:
            raise ValueError(f"{key} cannot be negative")

        return num

    @staticmethod
    def _parse_coordinate(key: str, value: str) -> Tuple[int, int]:
        parts = [v.strip() for v in value.split(",")]

        if len(parts) != 2:
            raise ValueError(f"{key} must be 'x,y'")

        try:
            x, y = int(parts[0]), int(parts[1])
        except ValueError:
            raise ValueError(f"{key} must contain integers")

        if x < 0 or y < 0:
            raise ValueError(f"{key} cannot contain negative values")

        return (x, y)

    @staticmethod
    def _parse_bool(key: str, value: str) -> bool:
        val = value.lower()
        if val not in {"true", "false"}:
            raise ValueError(f"{key} must be true or false")
        return val == "true"

    def as_dict(self) -> Dict[str, Any]:
        return self._data
