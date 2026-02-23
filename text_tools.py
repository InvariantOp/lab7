from __future__ import annotations

import re
from typing import List, Tuple


# ---------------- ШАГ 3 ----------------
def count_substring_case_insensitive(
    text: str,
    sub: str,
) -> int:
    """Подсчёт подстроки без учёта регистра (с перекрытиями)."""
    if not sub:
        return 0

    text_lower = text.casefold()
    sub_lower = sub.casefold()

    count = 0
    start = 0

    while True:
        idx = text_lower.find(sub_lower, start)
        if idx == -1:
            break
        count += 1
        start = idx + 1

    return count


# ---------------- ШАГ 7 ----------------
def normalize_spaces_and_get_length(text: str) -> int:
    """Удаляет лишние пробелы и возвращает длину."""
    normalized = " ".join(text.split())
    return len(normalized)


# ---------------- ШАГ 6 ----------------
def is_palindrome(text: str) -> bool:
    """Проверка палиндрома."""
    cleaned = "".join(
        ch for ch in text if ch.isalnum()
    ).casefold()
    return cleaned == cleaned[::-1]


# ---------------- ШАГ 1 ----------------
def build_ticket_summary(
    customer_name: str,
    unit_price: float,
    quantity: int,
    note: str,
) -> str:
    """Формирование шаблонной строки."""
    template = (
        "Заявка от клиента: {customer}\n"
        "Позиция: {qty} шт. по {price:.2f} EUR\n"
        "Итог: {total:.2f} EUR\n"
        "Заметка-палиндром: {pal}\n"
    )

    total = unit_price * quantity
    pal = "да" if is_palindrome(note) else "нет"

    return template.format(
        customer=customer_name,
        qty=quantity,
        price=unit_price,
        total=total,
        pal=pal,
    )


# ---------------- ШАГ 2 ----------------
def print_repeated_banner(
    prefix: str,
    core: str,
    suffix: str,
    times: int,
) -> None:
    """Вывод повторяющейся строки."""
    if times <= 0:
        print("(баннер не выведен)")
        return

    combined = f"{prefix}{core}{suffix}"

    for i in range(1, times + 1):
        print(f"{i}) {combined}")


# ---------------- ШАГ 4 ----------------
def print_between_indexes(
    text: str,
    start: int,
    end: int,
) -> None:
    """Вывод подстроки между индексами."""
    if 0 < start < end < len(text) - 1:
        print(text[start:end])
    else:
        print("(некорректные индексы)")


# ---------------- ШАГ 5 ----------------
_LATIN_LOOKALIKES = set(
    "ABEKMHOPCTXYabekmhopctxy"
)


def find_strings_with_latin_lookalikes(
    *texts: str,
) -> Tuple[List[str], int]:
    """Поиск слов с латинскими символами."""
    strings_with_latin: List[str] = []
    latin_word_count = 0

    for text in texts:
        words = re.findall(
            r"[A-Za-zА-Яа-яЁё]+",
            text,
        )

        text_has_latin = False

        for word in words:
            if any(
                ch in _LATIN_LOOKALIKES
                for ch in word
            ):
                latin_word_count += 1
                text_has_latin = True

        if text_has_latin:
            strings_with_latin.append(text)

    return strings_with_latin, latin_word_count


# ---------------- ШАГ 8 ----------------
def sentences_to_lines(text: str) -> str:
    """Замена конца предложения на перенос строки."""
    return re.sub(
        r"[.!?]+[\s]*",
        "\n",
        text.strip(),
    )


# ---------------- ШАГ 9 ----------------
def extract_emails(text: str) -> List[str]:
    """Извлечение email-адресов."""
    pattern = (
        r"\b[A-Za-z0-9._%+-]+@"
        r"[A-Za-z0-9.-]+\."
        r"[A-Za-z]{2,}\b"
    )
    return re.findall(pattern, text)


def build_acronym(phrase: str) -> str:
    """Формирование акронима."""
    words = re.findall(
        r"[A-Za-zА-Яа-яЁё0-9]+",
        phrase.strip(),
    )
    return "".join(
        w[0].upper()
        for w in words
        if w
    )


def mask_phone_numbers(text: str) -> str:
    """Маскировка телефонных номеров."""

    def repl(match: re.Match) -> str:
        digits = re.sub(
            r"\D",
            "",
            match.group(0),
        )
        if len(digits) < 2:
            return match.group(0)
        return "***-***-" + digits[-2:]

    pattern = r"\+?\d[\d\s()\-]{7,}\d"
    return re.sub(pattern, repl, text)
