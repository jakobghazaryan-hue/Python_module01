class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self.total_growth: float = 0.0

    def grow(self) -> None:
        growth_rate: float = 0.8
        self.height += growth_rate
        self.total_growth += growth_rate

    def ft_age(self) -> None:
        self.age += 1

    def ft_sum(self) -> None:
        print(f"Growth this week: {round(self.total_growth, 1)}cm")

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")


def main() -> None:
    plant: Plant = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    plant.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant.grow()
        plant.ft_age()
        plant.show()
    plant.ft_sum()


if __name__ == "__main__":
    main()
