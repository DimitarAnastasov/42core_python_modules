class Plant:
    name: str
    height: float
    plant_age: int
    growth_rate: float

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, "
              f"{self.plant_age} days old")

    def grow(self) -> None:
        self.height = self.height + self.growth_rate

    def age(self) -> None:
        self.plant_age = self.plant_age + 1


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.plant_age = 30
    rose.growth_rate = 0.8

    print("=== Garden Plant Growth ===")
    rose.show()
    start_height = rose.height
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose.height - start_height, 1)}cm")
