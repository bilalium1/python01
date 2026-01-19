class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plants = {
        "Rose": (25, 30),
        "Oak": (200, 365),
        "Cactus": (5, 90),
        "Sunflower": (80, 45),
        "Fern": (15, 120),
    }
    for name, (height, age) in plants.items():
        Plant(name, height, age)
    print(f"\nTotal plants created: {len(plants)}")
