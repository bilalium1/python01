class SecurePlant:
    def __init__(self, name: str, height: int, age: int):
        self.__name = name
        self.__height = height
        self.__age = age
        print(f"Plant created: {self.__name}")

    def get_height(self):
        return self.__height

    def get_age(self):
        return self.__age

    def set_height(self, height: int):
        if (height < 0):
            print(
                f"\nInvalid operation attempted: height {height}cm [REJECTED]"
                )
            print("Security: Negative height rejected")
        elif (height == 0):
            print("\nInvalid operation attempted: height 0cm [REJECTED]")
            print("Security: No height rejected")
        else:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age: int):
        if (age < 0):
            print(
                f"\nInvalid operation attempted: height {age} days [REJECTED]"
                )
            print("Security: Negative height rejected")
        elif (age == 0):
            print("\nInvalid operation attempted: height 0 days [REJECTED]")
            print("Security: No height rejected")
        else:
            self.__age = age
            print(f"Height updated: {age} days [OK]")

    def get_info(self):
        print(
            "Current plant:"
            f"{self.__name} ({self.__height}cm, {self.__age} days)"
            )


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = SecurePlant("Rose", 10, 5)
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-5)
