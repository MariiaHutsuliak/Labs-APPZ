class Coach:
    """
    Клас, що представляє тренера спортивного клубу.

    Attributes:
        coach_id (int): Унікальний ідентифікатор тренера.
        name (str): Ім’я тренера.
        specialization (str): Спеціалізація тренера (наприклад, "strength", "cardio").
    """

    def __init__(self, coach_id: int, name: str, specialization: str):
        """
        Ініціалізація нового тренера.

        Args:
            coach_id (int): Унікальний ID тренера.
            name (str): Ім’я тренера.
            specialization (str): Спеціалізація тренера.
        """
        self.coach_id = coach_id
        self.name = name
        self.specialization = specialization

    def lead_session(self, session_id: int):
        """
        Симулює проведення тренувальної сесії тренером.

        Args:
            session_id (int): Ідентифікатор сесії.
        """
        print(f"[Coach] {self.name} is leading session #{session_id} ({self.specialization})")

    def __str__(self) -> str:
        """
        Повертає строкове представлення об’єкта.

        Returns:
            str: Текстове представлення тренера.
        """
        return f"Coach(id={self.coach_id}, name={self.name}, specialization={self.specialization})"
