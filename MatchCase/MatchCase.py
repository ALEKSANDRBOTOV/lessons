
def describe_event(event):
    """Описывает событие вебхука одной строкой для ленты."""
    match event:
        case {"type": "payment", "amount": int(amount)} if not isinstance(amount, bool):
            return f"оплата {amount} ₽"
        case {"type": "refund", "amount": int(amount)} if not isinstance(amount, bool):
            return f"возврат {amount} ₽"
        case {"type": "signup", "email": str(email)}:
            return f"регистрация {email}"
        case {"type": "payment" | "refund" | "signup"}:
            return "битое событие"
        case _:
            return "неизвестное событие"
# Пример использования:
# describe_event({"type": "payment", "amount": 990})  # "оплата 990 ₽"
