from unittest.mock import patch

import pytest
from analyzer import analyze_cashback


@pytest.fixture
def sample_operations():
    """Фикстура, возвращающая пример списка банковских операций."""
    return [
        {"category": "food", "amount": 100},
        {"category": "transport", "amount": 50},
        {"category": "food", "amount": 200},
    ]


def test_analyze_cashback_valid_category(sample_operations):
    """Тест: получение кешбэка для существующей категории."""
    result = analyze_cashback(sample_operations, "food")
    assert result == {"category": "food", "cashback": 300}


def test_analyze_cashback_invalid_category(sample_operations):
    """Тест: получение кешбэка для несуществующей категории."""
    result = analyze_cashback(sample_operations, "entertainment")
    assert result == {"category": "entertainment", "cashback": 0}


@patch("analyzer.get_operations_from_db")  # Имя вашей реальной функции
def test_analyze_with_mock(mock_get_operations, sample_operations):
    """Тест с использованием Mock для внешней зависимости."""
    mock_get_operations.return_value = sample_operations
    data_from_db = mock_get_operations()
    result = analyze_cashback(data_from_db, "transport")
    assert result == {"category": "transport", "cashback": 50}
