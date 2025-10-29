# -*- coding: utf-8 -*-

from Types import DataType
from DataReader import DataReader


class TextDataReader(DataReader):
    """Класс для чтения данных о студентах из текстового файла (.txt)."""

    def __init__(self) -> None:
        self.key: str = ""
        self.students: DataType = {}

    def read(self, path: str) -> DataType:
        """Читает файл построчно и формирует структуру данных."""
        with open(path, encoding='utf-8') as file:
            for line in file:
                if not line.startswith(" "):
                    # новая строка — имя студента
                    self.key = line.strip()
                    self.students[self.key] = []
                else:
                    # строка с оценкой: предмет:балл
                    subj, score = line.split(":", maxsplit=1)
                    self.students[self.key].append(
                        (subj.strip(), int(score.strip()))
                    )
        return self.students
