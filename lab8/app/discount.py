import os


def final_price(amount: int) -> int:
    """Вернуть стоимость заказа в целых рублях с учётом скидки."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= 5000:
        return amount * 95 // 100
    return amount
