# main.py - расчёт показателей онлайн-опроса
answers = [4, 5, 3, 5, 4, 2, 5, 4]


def average(values):
    """Среднее арифметическое по списку оценок."""
    return sum(values) / len(values)


def main():
    print("Количество ответов:", len(answers))
    print("Средний балл: %.2f" % average(answers))


if __name__ == "__main__":
    main()
