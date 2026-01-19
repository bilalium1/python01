class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height += 1

    def age_up(self) -> None:
        self.age += 1

    def get_info(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    day = 1
    growth = 6
    rose = Plant("rose", 25, 30)
    rose.get_info()
    print(f"=== Day {day} ===")
    rose.get_info()
    while (day <= growth):
        rose.grow()
        rose.age_up()
        day += 1
    print(f"=== Day {day} ===")
    rose.get_info()
    print(f"Growth this week: +{growth}cm")
