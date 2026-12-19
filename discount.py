DISCOUNT_THRESHOLD = 1000
STUDENT_DISCOUNT_RATE = 0.10


def calculate_discount(total, is_student):
    if total < 0:
        raise ValueError("Сумма заказа не может быть отрицательной")

    if is_student and total >= DISCOUNT_THRESHOLD:
        return round(total * (1 - STUDENT_DISCOUNT_RATE), 2)

    return total
