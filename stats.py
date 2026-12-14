# stats.py - статистика по ответам
answers = [4, 5, 3, 5, 4, 2, 5, 4]


def count_answers(values):
    """Количество ответов."""
    return len(values)


def average(values):
    """Средний балл."""
    return sum(values) / len(values)


def share_above(values, threshold=4):
    """Доля оценок не ниже порога, в процентах."""
    good = [v for v in values if v >= threshold]
    return 100.0 * len(good) / len(values)
