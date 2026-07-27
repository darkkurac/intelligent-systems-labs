class ExpertSystem:
    def __init__(self):
        self.facts = set()          # База фактов
        self.rules = []             # База правил
        self.last_explanation = []  # История последнего вывода

    def add_fact(self, fact):
        fact = fact.strip()
        if fact:
            self.facts.add(fact)

    def add_rule(self, name, conditions, result):
        cleaned_conditions = {c.strip() for c in conditions if c.strip()}
        result = result.strip()

        if not name.strip() or not cleaned_conditions or not result:
            print("Правило не добавлено: заполнены не все поля.")
            return

        self.rules.append({
            "name": name.strip(),
            "if": cleaned_conditions,
            "then": result
        })
        print(f"Правило {name.strip()} добавлено.")

    def show_facts(self):
        if not self.facts:
            print("Фактов пока нет.")
            return

        print("\nТекущие факты:")
        for i, fact in enumerate(sorted(self.facts), 1):
            print(f"{i}. {fact}")

    def show_rules(self):
        if not self.rules:
            print("Правил пока нет.")
            return

        print("\nСписок правил:")
        for rule in self.rules:
            conditions = " И ".join(sorted(rule["if"]))
            print(f"{rule['name']}: ЕСЛИ {conditions}, ТО {rule['then']}")

    def infer(self, max_iterations=10):
        self.last_explanation = []
        new_results = []

        for iteration in range(1, max_iterations + 1):
            new_facts_found = False

            for rule in self.rules:
                if rule["if"].issubset(self.facts) and rule["then"] not in self.facts:
                    self.facts.add(rule["then"])
                    new_results.append(rule["then"])
                    self.last_explanation.append({
                        "step": len(self.last_explanation) + 1,
                        "iteration": iteration,
                        "rule": rule["name"],
                        "conditions": sorted(rule["if"]),
                        "result": rule["then"]
                    })
                    new_facts_found = True

            if not new_facts_found:
                break

        return new_results

    def explain(self):
        if not self.last_explanation:
            print("Объяснение отсутствует: сначала выполните логический вывод.")
            return

        print("\nОбъяснение полученного результата:")
        for item in self.last_explanation:
            conditions = ", ".join(item["conditions"])
            print(
                f"Шаг {item['step']} (итерация {item['iteration']}): "
                f"сработало правило {item['rule']}, потому что известны факты: {conditions}. "
                f"Получен новый факт: {item['result']}"
            )

    def clear_facts(self):
        self.facts.clear()
        self.last_explanation = []
        print("Все факты очищены.")


def load_demo_knowledge(system):
    system.add_rule(
        "P1",
        ["любит фантастику", "нужна динамичная книга"],
        "подходит жанр научная фантастика"
    )
    system.add_rule(
        "P2",
        ["подходит жанр научная фантастика"],
        "рекомендуется книга Дюна"
    )
    system.add_rule(
        "P3",
        ["любит детективы", "нужен известный автор"],
        "подходит автор Артур Конан Дойл"
    )
    system.add_rule(
        "P4",
        ["подходит автор Артур Конан Дойл"],
        "рекомендуется книга Шерлок Холмс"
    )
    system.add_rule(
        "P5",
        ["любит классику", "нужен русский автор"],
        "подходит автор Лев Толстой"
    )
    system.add_rule(
        "P6",
        ["подходит автор Лев Толстой"],
        "рекомендуется книга Война и мир"
    )
    system.add_rule(
        "P7",
        ["нужна короткая книга", "интересна антиутопия"],
        "подходит книга 1984"
    )
    system.add_rule(
        "P8",
        ["подходит книга 1984"],
        "рекомендуется автор Джордж Оруэлл"
    )
    system.add_rule(
        "P9",
        ["нравятся приключения", "нужна книга для подростка"],
        "подходит жанр приключенческий роман"
    )
    system.add_rule(
        "P10",
        ["подходит жанр приключенческий роман"],
        "рекомендуется книга Остров сокровищ"
    )


def print_menu():
    print("\n" + "=" * 55)
    print("ЭКСПЕРТНАЯ СИСТЕМА ВЫБОРА КНИГ")
    print("=" * 55)
    print("1. Показать факты")
    print("2. Показать правила")
    print("3. Добавить исходный факт")
    print("4. Добавить новое правило")
    print("5. Выполнить логический вывод")
    print("6. Объяснить полученный результат")
    print("7. Очистить все факты")
    print("0. Выход")


def main():
    system = ExpertSystem()
    load_demo_knowledge(system)

    print("Демонстрационная база знаний загружена.")
    print("Для проверки можно добавить, например, факты:")
    print("- любит фантастику")
    print("- нужна динамичная книга")

    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            system.show_facts()

        elif choice == "2":
            system.show_rules()

        elif choice == "3":
            fact = input("Введите новый факт: ")
            system.add_fact(fact)
            print("Факт добавлен.")

        elif choice == "4":
            name = input("Имя правила (например, P11): ")
            conditions_input = input(
                "Введите условия через запятую: "
            )
            result = input("Введите результат правила: ")
            conditions = [c.strip() for c in conditions_input.split(",")]
            system.add_rule(name, conditions, result)

        elif choice == "5":
            results = system.infer()
            if results:
                print("\nПолученные результаты:")
                for i, result in enumerate(results, 1):
                    print(f"{i}. {result}")
            else:
                print("Новых результатов не получено.")

        elif choice == "6":
            system.explain()

        elif choice == "7":
            system.clear_facts()

        elif choice == "0":
            print("Работа программы завершена.")
            break

        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()
