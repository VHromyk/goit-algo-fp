from task1 import run_task1
from task2 import run_task2
from task3 import run_task3
from task4 import run_task4
from task5 import run_task5
from task6 import run_task6
from task7 import run_task7


def separator(n):
    print(f"\n{'=' * 50}\n")


if __name__ == "__main__":
    run_task1()
    separator(1)
    run_task2()   # відкриє вікно matplotlib (спочатку запитає рівень рекурсії)
    separator(2)
    run_task3()
    separator(3)
    run_task4()   # відкриє вікно matplotlib
    separator(4)
    run_task5()   # відкриє два вікна matplotlib (DFS і BFS)
    separator(5)
    run_task6()
    separator(6)
    run_task7()   # відкриє вікно matplotlib
