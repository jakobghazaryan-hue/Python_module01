class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = float(height)

        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = int(age)

        print(f"Plant created: {self._name}:"
              f"{self._height}cm, {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(value)
            print(f"Height updated: {int(self._height)}cm")

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = int(value)
            print(f"Age updated: {self._age} days")

    def status(self) -> None:
        print(f"Current state: {self._name}:"
              f"{self._height}cm, {self._age} days old")


def main() -> None:
    print("=== Garden Security System ===")
    p = Plant("Rose", 15.0, 10)
    p.set_height(25)
    p.set_age(30)
    p.set_height(-5)
    p.set_age(-1)
    p.status()


if __name__ == "__main__":
    main()
