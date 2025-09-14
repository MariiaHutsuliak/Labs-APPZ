import queue
import threading
from abc import ABC, abstractmethod
from member import Member

class Equipment:
    """
    Клас, що представляє спортивне обладнання.

    Attributes:
        equipment_id (int): Унікальний ідентифікатор обладнання.
        name (str): Назва обладнання.
        category (str): Категорія обладнання (наприклад, "cardio", "strength").
    """

    def __init__(self, equipment_id: int, name: str, category: str):
        """
        Ініціалізація нового об’єкта обладнання.

        Args:
            equipment_id (int): Унікальний ID обладнання.
            name (str): Назва обладнання.
            category (str): Категорія обладнання.
        """
        self.equipment_id = equipment_id
        self.name = name
        self.category = category

    def use(self, member: Member):
        """
        Симулює використання обладнання учасником клубу.

        Args:
            member (Member): Об’єкт члена клубу, який використовує обладнання.
        """
        print(f"[Equipment] {member.name} is using {self.name}")

    def reset(self):
        """Скидає обладнання для наступного використання."""
        print(f"[Equipment] {self.name} prepared for the next use:")

    def __str__(self) -> str:
        """
        Повертає строкове представлення обладнання.

        Returns:
            str: Текстове представлення об’єкта Equipment.
        """
        return f"Equipment(id={self.equipment_id}, name={self.name}, category={self.category})"


class EquipmentFactory(ABC):
    """Абстрактна фабрика для створення обладнання."""

    @abstractmethod
    def create_treadmill(self, eid: int) -> Equipment:
        """Створює бігову доріжку."""
        pass

    @abstractmethod
    def create_bench(self, eid: int) -> Equipment:
        """Створює силову лавку."""
        pass


class SmallGymEquipmentFactory(EquipmentFactory):
    """Фабрика обладнання для малого спортзалу."""

    def create_treadmill(self, eid: int) -> Equipment:
        return Equipment(eid, "Treadmill Basic", "cardio")

    def create_bench(self, eid: int) -> Equipment:
        return Equipment(eid, "Flat Bench", "strength")


class ProGymEquipmentFactory(EquipmentFactory):
    """Фабрика обладнання для преміум спортзалу."""

    def create_treadmill(self, eid: int) -> Equipment:
        return Equipment(eid, "Treadmill Pro X", "cardio")

    def create_bench(self, eid: int) -> Equipment:
        return Equipment(eid, "Pro Adjustable Bench", "strength")


class EquipmentPool:
    """
    Пул об’єктів для обладнання (Object Pool Pattern).

    Дозволяє повторно використовувати об’єкти обладнання без необхідності їх постійного створення.
    """

    def __init__(self, factory: EquipmentFactory, pre_create: int = 2, category: str = "cardio"):
        """
        Ініціалізація пулу обладнання.

        Args:
            factory (EquipmentFactory): Фабрика для створення обладнання.
            pre_create (int): Кількість об’єктів для попереднього створення.
            category (str): Категорія обладнання ("cardio" або "strength").
        """
        self._factory = factory
        self._pool: queue.Queue[Equipment] = queue.Queue()
        self._next_id = 1000
        self._lock = threading.Lock()
        self.category = category

        for _ in range(pre_create):
            self._pool.put(self._create_new())
        print(f"[EquipmentPool] Pre-created {pre_create} equipment(s) of category '{category}'")

    def _create_new(self) -> Equipment:
        """
        Створює новий об’єкт обладнання за допомогою фабрики.

        Returns:
            Equipment: Новостворене обладнання.
        """
        with self._lock:
            eid = self._next_id
            self._next_id += 1

        if self.category == 'cardio':
            eq = self._factory.create_treadmill(eid)
        else:
            eq = self._factory.create_bench(eid)
        return eq

    def acquire(self) -> Equipment:
        """
        Отримує обладнання з пулу. Якщо пул порожній, створює новий об’єкт.

        Returns:
            Equipment: Об’єкт обладнання.
        """
        if not self._pool.empty():
            eq = self._pool.get()
            print(f"[EquipmentPool] Acquired {eq} from pool")
            return eq
        else:
            eq = self._create_new()
            print(f"[EquipmentPool] Pool empty — created new equipment {eq}")
            return eq

    def release(self, eq: Equipment) -> None:
        """
        Повертає обладнання назад у пул після використання.

        Args:
            eq (Equipment): Об’єкт, що повертається у пул.
        """
        eq.reset()
        self._pool.put(eq)
        print(f"[EquipmentPool] Released {eq} back to pool")
