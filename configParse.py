from ErrorHandler import ParseError


class ConfigParse():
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

    def __init__(self, filename: str):
        self.filename = filename
        self.data = {}
        self._parsed = False

    def get_key(self, key):
        isvalid = False
        for k in self.KEYS:
            if k == key:
                isvalid = True
        if not isvalid:
            print(f"Error {key} is not found")
            return None
        try:
            self.parse_config()
        except ParseError as e:
            print("Error ", e)
            return None
        return self.data.get(key)

    def get_config(self):
        try:
            data = self.parse_config()
            return data
        except ParseError as e:
            print("Error ", e)
            return None

    def parse_config(self):
        if self._parsed:
            return
        with open(self.filename, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                key, value = self.parse_line(line)
                self.convert_value(key, value)
            self.check_keys()
            self._parsed = True
            return self.data

    def parse_line(self, line):
        line = line.split("=")

        if len(line) != 2:
            raise ParseError("wrong number of keys and values")

        key, value = line
        if not key or not value:
            raise ParseError("key or value is empty")

        if key not in self.KEYS:
            raise ParseError(f"unknown key: {key}")

        return key, value

    def convert_value(self, key, value):
        size = ["WIDTH", "HEIGHT", "SEED"]
        coord = ["ENTRY", "EXIT"]

        if key in size:
            try:
                num = int(value)
                if num > 0:
                    self.data[key] = num
                else:
                    raise ValueError("")
            except ValueError:
                raise ParseError("wrong value")

        elif key in coord:
            try:
                coords = tuple(
                    int(v.strip()) for v in value.split(',')
                            )
                if len(coords) != 2:
                    raise ParseError("value contains wrong number")
                self.data[key] = coords
            except ValueError:
                raise ParseError("wrong value")

        elif key == "PERFECT":
            if value not in ["True", "False"]:
                raise ParseError("wrong value")
            self.data[key] = value == "True"

        elif key == "OUTPUT_FILE":
            if value == "maze.txt":
                self.data[key] = value
            else:
                raise ParseError("wrong value")
        elif key == "ALGO":
            if value == "DFS" or value == "PRIM":
                self.data[key] = value
            else:
                raise ParseError("wrong value")
        # elif key == "SEED":
        #     if value is None:
        #         self.data[key] = None
        #     else:
        #         try:
        #             num = int(value)
        #             self.data[key] = num
        #         except ValueError:
        #             raise ParseError("wrong value")


    def check_keys(self):
        missing = set(self.data.keys()) == set(self.KEYS)
        if not missing:
            raise ParseError("missing keys")
