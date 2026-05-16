class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_calls: int = 0
            self.age_calls: int = 0
            self.show_calls: int = 0

        def display(self) -> None:
            print(f"Stats: {self.grow_calls} grow, "
                  f"{self.age_calls} age, {self.show_calls} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self._stats: "Plant.Stats" = self.Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def grow(self) -> None:
        self._stats.grow_calls += 1
        self.height += 8.0

    def age_up(self) -> None:
        self._stats.age_calls += 1
        self.age += 20

    def show(self) -> None:
        self._stats.show_calls += 1
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def print_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self.is_bloomed: bool = False

    def bloom(self) -> None:
        self.is_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        status: str = "is blooming beautifully!" if self.is_bloomed \
            else "has not bloomed yet"
        print(f"{self.name} {status}")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = trunk_diameter
        self.shade_calls: int = 0

    def produce_shade(self) -> None:
        self.shade_calls += 1
        print(f"Tree {self.name} now produces a shade of "
              f"{self.height}cm long and {self.trunk_diameter}cm wide.")

    def print_stats(self) -> None:
        super().print_stats()
        print(f"{self.shade_calls} shade")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds_count: int = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds_count = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds_count}")


def display_analytics(plant_obj: Plant) -> None:
    print(f"[statistics for {plant_obj.name}]")
    plant_obj.print_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_analytics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_analytics(rose)

    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_analytics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_analytics(oak)

    print("=== Seed")
    sun: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    sun.show()
    print("[make sunflower grow, age and bloom]")
    sun.grow()
    sun.age_up()
    sun.bloom()
    sun.show()
    display_analytics(sun)

    print("=== Anonymous")
    anon: Plant = Plant.create_anonymous()
    anon.show()
    display_analytics(anon)


if __name__ == "__main__":
    main()
