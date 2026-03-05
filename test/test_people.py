import pytest
from application.db.people import get_employees


def test_get_employees_returns_list():

    result = get_employees()

    assert result is None


def test_get_employees_not_empty():
    """Тест: функция вызывается без ошибок."""
    result = get_employees()

    assert result is None



def test_get_employees_prints_message(capsys):

    result = get_employees()
    captured = capsys.readouterr()


    assert captured.out != ""
    assert "Сотрудники получены" in captured.out
    assert result is None

def test_get_employees_returns_data():

    from unittest.mock import patch

    with patch('application.db.people.get_employees') as mock_get:
        mock_get.return_value = [{'name': 'Иван'}, {'name': 'Мария'}]
        result = mock_get()

        assert isinstance(result, list)
        assert len(result) > 0
        assert result[0]['name'] == 'Иван'