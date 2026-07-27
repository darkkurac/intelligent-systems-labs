import numpy as np


# -----------------------------
# Функции принадлежности
# -----------------------------
def fuzzy_low(x, x_min, x_max):
    if x <= x_min:
        return 1.0
    if x >= x_max:
        return 0.0
    return (x_max - x) / (x_max - x_min)


def fuzzy_medium(x, x_min, x_mid, x_max):
    if x <= x_min or x >= x_max:
        return 0.0
    if x == x_mid:
        return 1.0
    if x < x_mid:
        return (x - x_min) / (x_mid - x_min)
    return (x_max - x) / (x_max - x_mid)


def fuzzy_high(x, x_min, x_max):
    if x <= x_min:
        return 0.0
    if x >= x_max:
        return 1.0
    return (x - x_min) / (x_max - x_min)


# -----------------------------
# Методы суперпозиции
# -----------------------------
def superposition_max(a, b):
    return np.maximum(a, b)


def superposition_algebraic_sum(a, b):
    return a + b - a * b


# -----------------------------
# Методы дефаззификации
# -----------------------------
def defuzzify_centroid(x, mu):
    denominator = np.sum(mu)
    if denominator == 0:
        return 0.0
    return float(np.sum(x * mu) / denominator)


def defuzzify_lom(x, mu):
    max_mu = np.max(mu)
    if max_mu == 0:
        return 0.0
    indices = np.where(mu == max_mu)[0]
    return float(x[indices[-1]])


# -----------------------------
# Лингвистическая интерпретация результата
# -----------------------------
def brake_label(value):
    low = fuzzy_low(value, 0, 40)
    medium = fuzzy_medium(value, 20, 50, 80)
    high = fuzzy_high(value, 60, 100)

    labels = {
        "Слабое торможение": low,
        "Среднее торможение": medium,
        "Сильное торможение": high,
    }
    return max(labels, key=labels.get)


# -----------------------------
# Основная программа
# -----------------------------
def main():
    print("Нечеткая система: управление автомобилем при обнаружении препятствия")
    print("Выход: рекомендуемая интенсивность торможения (0-100%)\n")

    speed = float(input("Введите скорость автомобиля (0-120 км/ч): "))
    distance = float(input("Введите расстояние до препятствия (0-100 м): "))

    print("\nВыберите метод суперпозиции:")
    print("1 - max(a, b)")
    print("2 - a + b - a*b (алгебраическая сумма)")
    super_choice = input("Ваш выбор (1/2): ").strip()

    print("\nВыберите метод дефаззификации:")
    print("1 - Центр тяжести (centroid)")
    print("2 - Максимум (largest of max)")
    defuzz_choice = input("Ваш выбор (1/2): ").strip()

    # Входные лингвистические переменные
    speed_low = fuzzy_low(speed, 0, 60)
    speed_medium = fuzzy_medium(speed, 30, 60, 90)
    speed_high = fuzzy_high(speed, 60, 120)

    distance_near = fuzzy_low(distance, 0, 40)
    distance_medium = fuzzy_medium(distance, 20, 50, 80)
    distance_far = fuzzy_high(distance, 60, 100)

    # Правила
    # 1. Если скорость низкая ИЛИ расстояние большое, то торможение слабое.
    # 2. Если скорость средняя И расстояние среднее, то торможение среднее.
    # 3. Если скорость высокая ИЛИ расстояние маленькое, то торможение сильное.
    rule_low = max(speed_low, distance_far)
    rule_medium = min(speed_medium, distance_medium)
    rule_high = max(speed_high, distance_near)

    # Универсум выходной переменной
    brake_x = np.arange(0, 101, 1)

    brake_low_set = np.array([fuzzy_low(x, 0, 40) for x in brake_x])
    brake_medium_set = np.array([fuzzy_medium(x, 20, 50, 80) for x in brake_x])
    brake_high_set = np.array([fuzzy_high(x, 60, 100) for x in brake_x])

    # Усечение выходных множеств по правилам
    out_low = np.minimum(rule_low, brake_low_set)
    out_medium = np.minimum(rule_medium, brake_medium_set)
    out_high = np.minimum(rule_high, brake_high_set)

    # Выбор метода суперпозиции
    if super_choice == "1":
        aggregate = superposition_max(superposition_max(out_low, out_medium), out_high)
        super_name = "max(a, b)"
    else:
        aggregate = superposition_algebraic_sum(
            superposition_algebraic_sum(out_low, out_medium),
            out_high,
        )
        super_name = "a + b - a*b"

    # Выбор метода дефаззификации
    if defuzz_choice == "1":
        brake_value = defuzzify_centroid(brake_x, aggregate)
        defuzz_name = "centroid"
    else:
        brake_value = defuzzify_lom(brake_x, aggregate)
        defuzz_name = "largest of max"

    result_label = brake_label(brake_value)

    print("\n--- Результаты ---")
    print(f"Метод суперпозиции: {super_name}")
    print(f"Метод дефаззификации: {defuzz_name}\n")

    print("Степени принадлежности (входы):")
    print("Скорость:")
    print(f"  low:    {speed_low:.2f}")
    print(f"  medium: {speed_medium:.2f}")
    print(f"  high:   {speed_high:.2f}")

    print("Расстояние до препятствия:")
    print(f"  near:   {distance_near:.2f}")
    print(f"  medium: {distance_medium:.2f}")
    print(f"  far:    {distance_far:.2f}")

    print("\nСтепени активации правил:")
    print(f"  R1 (слабое торможение):  {rule_low:.2f}")
    print(f"  R2 (среднее торможение): {rule_medium:.2f}")
    print(f"  R3 (сильное торможение): {rule_high:.2f}")

    print("\nСтепени принадлежности выхода (после правил):")
    print(f"  low:    {rule_low:.2f}")
    print(f"  medium: {rule_medium:.2f}")
    print(f"  high:   {rule_high:.2f}")

    print(f"\nИтоговая интенсивность торможения: {brake_value:.2f}% -> {result_label}")


if __name__ == "__main__":
    main()
