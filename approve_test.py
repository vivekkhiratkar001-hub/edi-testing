def add_numbers(a: int, b: int) -> int:
    return a + b


def calculate_average(numbers: list[int]) -> float:
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def main():
    values = [10, 20, 30]

    print("Sum:", add_numbers(10, 20))
    print("Average:", calculate_average(values))


if __name__ == "__main__":
    main()
