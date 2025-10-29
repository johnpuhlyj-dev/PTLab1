# -*- coding: utf-8 -*-

import pytest
from src.main import get_path_from_arguments


class TestMain:
    """Тестирование функции get_path_from_arguments."""

    @pytest.mark.parametrize(
        "args, expected",
        [
            (["-p", "data/data.txt"], "data/data.txt"),
            (["-p", "test.txt"], "test.txt")
        ]
    )
    def test_get_path_from_arguments(self, args: list[str], expected: str) -> None:
        """Проверка корректности извлечения аргумента пути к файлу."""
        result = get_path_from_arguments(args)
        assert result == expected
