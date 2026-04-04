import json


def analyze_cashback(operations: list, category: str) -> dict:
    """
    Возвращает JSON-совместимый словарь с суммой кешбэка по указанной категории.
    """
    total_cashback = sum(op.get("amount", 0) for op in operations if op.get("category") == category)
    return {"category": category, "cashback": total_cashback}


def get_cashback_json_response(operations: list, category: str) -> str:
    """Возвращает JSON-строку для HTTP-ответа."""
    result = analyze_cashback(operations, category)
    return json.dumps(result)
