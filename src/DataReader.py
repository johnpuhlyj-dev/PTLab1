from Types import DataType
from abc import ABC, abstractmethod


class DataReader(ABC):
    """Абстрактный класс для чтения данных студентов из файла."""

    @abstractmethod
    def read(self, path: str) -> DataType:
        """Метод для чтения данных из файла. 
        Должен быть реализован в дочерних классах."""
        pass