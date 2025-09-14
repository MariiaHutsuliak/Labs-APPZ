from abc import ABC, abstractmethod

class Membership(ABC):
    """
    Абстрактний клас для типів членства в спортклубі.

    Attributes:
        name (str): Назва членства.
        price (float): Вартість членства за місяць.
    """

    def __init__(self, name: str, price: float):
        """
        Ініціалізує абстрактний тип членства.

        Args:
            name (str): Назва членства.
            price (float): Вартість за місяць.
        """
        self.name = name
        self.price = price

    @abstractmethod
    def describe(self):
        """
        Виводить опис членства.
        Повинно бути реалізовано в підкласах.
        """
        pass


class StandardMembership(Membership):
    """
    Клас для стандартного членства.
    """

    def __init__(self):
        """Ініціалізація стандартного членства з фіксованою ціною."""
        super().__init__('Standard', 1500)

    def describe(self):
        """Виводить опис стандартного членства."""
        print(f"[Membership] {self.name} — ${self.price}/month")


class PremiumMembership(Membership):
    """
    Клас для преміум-членства.
    """

    def __init__(self):
        """Ініціалізація преміум-членства з фіксованою ціною."""
        super().__init__('Premium', 3000)

    def describe(self):
        """Виводить опис преміум-членства."""
        print(f"[Membership] {self.name} — ${self.price}/month")


class MembershipFactory(ABC):
    """
    Абстрактна фабрика для створення типів членства.
    """

    @abstractmethod
    def create_membership(self, membership_type: str) -> Membership:
        """
        Створює екземпляр членства заданого типу.

        Args:
            membership_type (str): Тип членства ('standard' або 'premium').

        Returns:
            Membership: Об’єкт підкласу Membership.
        """
        pass


class ConcreteMembershipFactory(MembershipFactory):
    """
    Конкретна фабрика для створення стандартного або преміум членства.
    """

    def create_membership(self, membership_type: str) -> Membership:
        """
        Повертає конкретний об’єкт членства.

        Args:
            membership_type (str): Тип членства ('standard' або 'premium').

        Returns:
            Membership: Створений об’єкт членства.

        Raises:
            ValueError: Якщо невідомий тип членства.
        """
        if membership_type == 'standard':
            return StandardMembership()
        elif membership_type == 'premium':
            return PremiumMembership()
        else:
            raise ValueError("Unknown membership type")
