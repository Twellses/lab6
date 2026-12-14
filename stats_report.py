# stats_report.py - вывод показателей опроса
from stats import answers, average, count_answers, share_above


def main():
    print("Ответов:", count_answers(answers))
    print("Средний балл: %.2f" % average(answers))
    print("Доля оценок 4 и выше: %.1f%%" % share_above(answers))


if __name__ == "__main__":
    main()
