import pytest


def calculate_salary(rate, hours):
    """Расчет зарплаты: ставка * часы"""
    if rate < 0 or hours < 0:
        raise ValueError("Ставка и часы не могут быть отрицательными")
    return rate * hours


class TestSalaryCalculator:
    """Тесты для расчета зарплаты"""

    def test_calculate_salary_positive(self):
        """Расчет с положительными значениями"""
        result = calculate_salary(1000, 5)
        assert result == 5000

    def test_calculate_salary_zero_hours(self):
        """Нулевое количество часов"""
        result = calculate_salary(200, 0)
        assert result == 0

    def test_calculate_salary_zero_rate(self):
        """Нулевая ставка"""
        result = calculate_salary(0, 10)
        assert result == 0

    @pytest.mark.parametrize("rate,hours,expected", [
        (100, 8, 800),
        (150, 6, 900),
        (200, 4, 800),
    ])
    def test_calculate_salary_parametrized(self, rate, hours, expected):
        """Тест с разными значениями"""
        result = calculate_salary(rate, hours)
        assert result == expected

    def test_calculate_salary_negative_input(self):
        """Отрицательные входные данные"""
        with pytest.raises(ValueError):
            calculate_salary(-100, 5)


if __name__ == '__main__':
    pytest.main([__file__])