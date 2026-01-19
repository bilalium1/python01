class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        print(f"{name} (Flower): {height}cm, {age} days, {color} color")

    def bloom(self):
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        print(
            f"{name} (Tree): {height}cm, "
            f"{age} days, {trunk_diameter}cm diameter"
            )

    def produce_shade(self):
        print(f"{self.name} provides 78 square meters of shade")


class vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        print(
            f"{name} (Vegetable): {height}cm, "
            "{age} days, {harvest_season} season"
            )

    def nutrition(self):
        print(f"{self.name} is rich in {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 25, 30, "red")
    rose.bloom()

    oak = Tree("Oak", 500, 1825, 50)
    oak.produce_shade()

    tomato = vegetable("Tomato", 80, 90, "summer", "vitamin C")
    tomato.nutrition()
