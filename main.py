# main.py - расчёт показателей онлайн-опроса
answers = [4, 5, 3, 5, 4, 2, 5, 4]


def average(values):
    """Среднее арифметическое по списку оценок."""
    return sum(values) / len(values)


def share_of_positive(values, threshold=4):
    """Доля оценок не ниже порога, в процентах."""
    good = [v for v in values if v >= threshold]
    return 100.0 * len(good) / len(values)


def main():
    print("Количество ответов:", len(answers))
    print("Средний балл: %.2f" % average(answers))
    print("Доля положительных ответов: %.1f%%"
          % share_of_positive(answers))
    print("Разброс оценок:", spread(answers))


if __name__ == "__main__":
    main()


def spread(values):
    """Разброс оценок: разность максимума и минимума."""
    return max(values) - min(values)
