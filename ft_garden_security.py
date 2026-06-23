class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height if height >= 0 else 0.0
        self._age = age if age >= 0 else 0
        print(
            f"Plant created:  {self.name}:  "
            f"{self._height:.1f}cm, {self._age} days old\n"
        )

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can’t be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated:  {int(self._height)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can’t be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated:  {self._age} days\n")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)

    rose.set_height(25)
    rose.set_age(30)

    rose.set_height(-5)
    rose.set_age(-10)

    print("\nCurrent state:", end=" ")
    rose.show()
