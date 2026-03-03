# calculator.py — базовые математические операции

def add(a: float, b: float) -> float:
    """Возвращает сумму a и b."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Возвращает разность a и b."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Возвращает произведение a и b."""
    return a * b

if __name__ == "__main__":
    print("2 + 3 =", add(2, 3))
    print("5 - 2 =", subtract(5, 2))
    print("4 * 3 =", multiply(4, 3))

