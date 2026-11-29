from Student import Student


if __name__ == "__main__":
    ania = Student("Ania", [60, 45, 70])
    bartek = Student("Bartek", [30, 40, 20])
    hania = Student("Hania", [0])
    print(ania.is_passed())
    print(bartek.is_passed())
    print(hania.is_passed())
