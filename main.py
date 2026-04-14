import os
from datetime import datetime
from functools import wraps


# ======================
# 1. Простой декоратор
# ======================

def logger(old_function):

    @wraps(old_function)
    def new_function(*args, **kwargs):
        result = old_function(*args, **kwargs)

        log_line = (
            f"{datetime.now()} | "
            f"{old_function.__name__} | "
            f"args: {args}, kwargs: {kwargs} | "
            f"result: {result}\n"
        )

        with open("main.log", "a", encoding="utf-8") as f:
            f.write(log_line)

        return result

    return new_function


# ======================
# 2. Параметризованный декоратор
# ======================

def logger_with_path(path):

    def __logger(old_function):

        @wraps(old_function)
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)

            log_line = (
                f"{datetime.now()} | "
                f"{old_function.__name__} | "
                f"args: {args}, kwargs: {kwargs} | "
                f"result: {result}\n"
            )

            with open(path, "a", encoding="utf-8") as f:
                f.write(log_line)

            return result

        return new_function

    return __logger


# ======================
# ТЕСТ 1
# ======================

def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world()
    assert summator(2, 2) == 4
    assert div(6, 2) == 3

    assert os.path.exists(path)

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path) as f:
        content = f.read()

    assert 'summator' in content

    for item in (4.3, 2.2, 6.5):
        assert str(item) in content


# ======================
# ТЕСТ 2
# ======================

def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger_with_path(path)
        def hello_world():
            return 'Hello World'

        @logger_with_path(path)
        def summator(a, b=0):
            return a + b

        @logger_with_path(path)
        def div(a, b):
            return a / b

        assert hello_world() == 'Hello World'
        assert summator(2, 2) == 4
        assert div(6, 2) == 3
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path)

        with open(path) as f:
            content = f.read()

        assert 'summator' in content

        for item in (4.3, 2.2, 6.5):
            assert str(item) in content


# ======================
# Применение логгера
# ======================

@logger
def multiply(a, b):
    return a * b


if __name__ == '__main__':
    test_1()
    test_2()

    print(multiply(3, 4))
    print("✅ Все тесты пройдены")