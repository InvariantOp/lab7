from text_tools import (
    build_ticket_summary,  # шаг 1
    print_repeated_banner,  # шаг 2
    count_substring_case_insensitive,  # шаг 3
    print_between_indexes,  # шаг 4
    find_strings_with_latin_lookalikes,  # шаг 5
    is_palindrome,  # шаг 6
    normalize_spaces_and_get_length,  # шаг 7
    sentences_to_lines,  # шаг 8
    extract_emails,  # шаг 9 (1/3)
    build_acronym,  # шаг 9 (2/3)
    mask_phone_numbers,  # шаг 9 (3/3)
)


def run_all_demos() -> None:
    """Шаг 10: вызывает функции шагов 1–9."""

    print("=== Шаг 1 ===")
    note = "А роза упала на лапу Азора"
    summary = build_ticket_summary(
        customer_name="Ирина",
        unit_price=12.5,
        quantity=3,
        note=note,
    )
    print(summary)

    print("=== Шаг 2 ===")
    print_repeated_banner(
        prefix="[",
        core="ВНИМАНИЕ",
        suffix="]",
        times=3,
    )

    print("=== Шаг 3 ===")
    text_for_count = "Срочно! Срочно! Очень СРОЧНО!"
    count = count_substring_case_insensitive(
        text_for_count,
        "срочно",
    )
    print("Количество 'срочно' =", count)

    print("=== Шаг 4 ===")
    print_between_indexes(
        "Заявка №12345 обработана",
        7,
        12,
    )

    print("=== Шаг 5 ===")
    s1 = "Cпасибо за помощь, всё понятно."
    s2 = "Спасибо за помощь, всё понятно."
    s3 = "Проверьте код X1, он не запускается."

    bad_strings, bad_word_count = (
        find_strings_with_latin_lookalikes(s1, s2, s3)
    )

    print("Строки с латинскими символами:")
    for s in bad_strings:
        print("-", s)

    print(
        "Количество слов с латинской буквой =",
        bad_word_count,
    )

    print("=== Шаг 6 ===")
    print("Палиндром ли '12321'?", is_palindrome("12321"))
    print("Палиндром ли 'Кот'?", is_palindrome("Кот"))

    print("=== Шаг 7 ===")
    messy = " Это пример строки с пробелами "
    length_after = normalize_spaces_and_get_length(messy)
    print("Длина после нормализации =", length_after)

    print("=== Шаг 8 ===")
    multi = "Привет! Как дела? Всё хорошо. Отлично!!!"
    print(sentences_to_lines(multi))

    print("=== Шаг 9 ===")
    mail_text = (
        "Пишите на support@example.com "
        "или sales@shop.org, ответим быстро."
    )
    print("Email-ы:", extract_emails(mail_text))

    phrase = "Система обработки заявок клиента"
    print("Акроним:", build_acronym(phrase))

    phone_text = (
        "Мой номер +31 (6) 1234-5678, "
        "а второй: 8 999 111-22-33."
    )
    print("Маскировка телефонов:", mask_phone_numbers(phone_text))

    print("\n=== Завершено: все функции вызваны ===")


if __name__ == "__main__":
    run_all_demos()
