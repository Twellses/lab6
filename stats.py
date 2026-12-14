# stats.py - статистика по ответам
answers = [4, 5, 3, 5, 4, 2, 5, 4]


def count_answers(values):
    """Количество ответов."""
    return len(values)


def average(values):
    """Средний балл."""
    return sum(values) / len(values)
