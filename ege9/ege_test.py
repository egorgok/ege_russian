#!/usr/bin/env python3
"""Последовательный режим тренажёра словарных слов ЕГЭ."""

from ege_random import select_questions


def main() -> None:
    mistakes = []
    print("Последовательный тренажёр словарных слов ЕГЭ.")
    print("Введите слово целиком. Ctrl+C — завершить досрочно.\n")
    questions = select_questions()

    try:
        for number, item in enumerate(questions, start=1):
            word, mask = item[:2]
            hint = f" ({item[2]})" if len(item) > 2 else ""
            guess = input(f"{number}/{len(questions)}. {mask}{hint}: ").strip()
            if guess.casefold() == word.casefold():
                print("Верно!\n")
            else:
                mistakes.append((word, guess))
                print(f"Неверно. Правильное слово: {word}\n")
    except (KeyboardInterrupt, EOFError):
        print("\nТест остановлен.")

    print("Итог:")
    print(f"Ошибок: {len(mistakes)} из {len(questions)}")
    if mistakes:
        print("Слова с ошибками:")
        for word, guess in mistakes:
            entered = guess if guess else "(ответ не введён)"
            print(f"- {word} (ваш ответ: {entered})")
    else:
        print("Ошибок нет — отлично! Все слова написаны верно.")


if __name__ == "__main__":
    main()
