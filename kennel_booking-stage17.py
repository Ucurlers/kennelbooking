# === Stage 17: Слияние записей ===
# Project: KennelBooking
from itertools import product


def combine_reservations(base, other, field):
    """Слияние двух записей по одному полю с выбором победителя.

    Для каждого допустимого значения поля из другой записи создаётся
    отдельная копия base, в которой устанавливается выбранное значение.
    Победитель выбирается функцией pick: True -> значение из other,
    иначе -> значение из base.

    base  - исходная запись (бронь)
    other - запись, предоставляющая альтернативные значения
    field - имя поля, для которого берётся объединение
    pick  - callable(value_from_other) -> bool
    """
    result = []
    for value in (other.get(field),):
        if not value:
            continue
        candidate = dict(base)
        candidate[field] = value
        if pick(value):
            result.append(candidate)
    return result
