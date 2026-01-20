class GardenManager:
    def __init__(self, name):
        self.name = name
        self.gardens = []
        self.helper = self.GardenStats(self.garden)

    def add_garden(self, garden):
        self.gardens.append(garden)

    def grow_all_plants(self):
        for garden in self.gardens:
            garden.grow_plants()

    @classmethod
    def create_garden_network(cls, name, gardens):
        manager = cls(name)
        for garden in gardens:
            manager.add_garden(garden)
        return manager

    @staticmethod
    def validate_height(height):
        return height > 0

    class GardenStats:
        def __init__(self, gardens):
            self.gardens = gardens

        def count_plants(self):
            count = 0
            for garden in self.gardens:
                for plant in garden.plants:
                    count += 1
            return count

        def total_growth(self):
            total = 0
            for garden in self.gardens:
                for plant in garden.plants:
                    total += plant.height
            return total

        def plant_types(self):
            types = {Plant: 0, FloweringPlant: 0, PrizeFlower: 0}
            for garden in self.gardens:
                for plant in garden.plants:
                    if isinstance(plant, PrizeFlower):
                        types[PrizeFlower] += 1
                    elif isinstance(plant, FloweringPlant):
                        types[FloweringPlant] += 1
                    else:
                        types[Plant] += 1
            return types

        def garden_score(self):
            score = 0
            for garden in self.gardens:
                for plant in garden.plants:
                    score += plant.height
                    if isinstance(plant, PrizeFlower):
                        score += plant.prize_point + (plant.is_blooming * 15)
                    elif isinstance(plant, FloweringPlant):
                        score += plant.is_blooming * 15


class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def grow(self, amount: int):
        self.height += amount


class FloweringPlant(Plant):
    def __init__(self, name, height, age, color, is_blooming):
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = is_blooming


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, age, color, is_blooming, prize_points):
        super().__init__(name, height, age, color, is_blooming)
        self.prize_points = prize_points


class Garden:
    def __init__(self, owner: str):
        self.owner = owner
        self.plants = []

    def add_plant(self, plant: Plant):
        self.plants.append(plant)
        print(f"Added {self.name} to {self.owner}'s garden")

    def grow_plants(self, amount: int):
        print(f"{self.owner} is helping the plants grow..")
        for plant in self.plants:
            plant.grow(amount)
            print(f"{plant.name} grew {amount}cm")

    def get_report(self, amount: int):
        print(f"{self.owner}")