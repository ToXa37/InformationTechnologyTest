class Question:
    def __init__(self, prompt, options, correct_answer):
        self.prompt = prompt
        self.options = options
        self.correct_answer = correct_answer

    def display_question(self):
        print(self.prompt)
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")
        print()


def run_test(questions):
    score = 0
    for i, question in enumerate(questions, 1):
        question.display_question()

        while True:
            try:
                user_answer = int(input("Ваша відповідь (введіть номер): "))
                if 1 <= user_answer <= len(question.options):
                    break
                else:
                    print(f"Будь ласка, введіть число від 1 до {len(question.options)}")
            except ValueError:
                print("Будь ласка, введіть число")

        if user_answer == question.correct_answer:
            print("Правильно!\n")
            score += 1
        else:
            print(
                f"Неправильно. Правильна відповідь: {question.correct_answer}. {question.options[question.correct_answer - 1]}\n")

    print(f"Тест завершено! Ваш результат: {score}/{len(questions)}")

    # Оцінка результату
    percentage = (score / len(questions)) * 100
    if percentage >= 80:
        print("Відмінно!")
    elif percentage >= 60:
        print("Добре!")
    elif percentage >= 40:
        print("Задовільно!")
    else:
        print("Потрібно повторити матеріал.")


def main():
    print("Ласкаво просимо до тесту з інформаційних технологій!")
    print("Відповідайте на запитання, вводячи номер правильної відповіді.\n")

    # Створюємо питання для тесту
    questions = [
        Question(
            "1. Що таке HTML?",
            ["Мова програмування", "Мова розмітки гіпертексту", "Система управління базами даних",
             "Мережевий протокол"],
            2
        ),
        Question(
            "2. Що означає абревіатура CPU?",
            ["Central Processing Unit", "Computer Personal Unit", "Central Protocol Unit",
             "Central Processor Universal"],
            1
        ),
        Question(
            "3. Яка з цих мов програмування є об'єктно-орієнтованою?",
            ["HTML", "CSS", "Python", "XML"],
            3
        ),
        Question(
            "4. Що таке операційна система?",
            ["Програма для перегляду веб-сторінок", "Програмне забезпечення, що керує апаратними ресурсами комп'ютера",
             "Пристрій зберігання даних", "Мережевий пристрій"],
            2
        ),
        Question(
            "5. Що таке алгоритм?",
            ["Мова програмування", "Послідовність інструкцій для вирішення задачі", "Апаратний компонент комп'ютера",
             "База даних"],
            2
        )
    ]

    run_test(questions)

    # Можливість пройти тест ще раз
    while True:
        again = input("\nБажаєте пройти тест ще раз? (так/ні): ").lower()
        if again == 'так':
            print()
            run_test(questions)
        elif again == 'ні':
            print("Дякуємо за участь!")
            break
        else:
            print("Будь ласка, введіть 'так' або 'ні'")


if __name__ == "__main__":
    main()
