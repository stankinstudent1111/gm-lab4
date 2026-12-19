def calculate_discount(total, is_student):
    if is_student and total >= 1000:
        return total * 0.9
    return total
