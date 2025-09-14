class TrainingPlan:
    """
    Клас, що представляє тренувальний план.

    Attributes:
        name (str): Назва плану.
        exercises (list): Список вправ.
        duration (int): Тривалість тренування в хвилинах.
        level (str): Рівень складності плану (наприклад, "beginner").
    """

    def __init__(self, name: str):
        """
        Ініціалізує новий тренувальний план.

        Args:
            name (str): Назва плану.
        """
        self.name = name
        self.exercises = []
        self.duration = 0
        self.level = "beginner"

    def __repr__(self) -> str:
        """
        Повертає строкове представлення плану.

        Returns:
            str: Текстове представлення тренувального плану.
        """
        return f"TrainingPlan('{self.name}', {self.level}, {self.duration}min, {self.exercises})"


class TrainingPlanBuilder:
    """
    Будівельник тренувальних планів (Builder Pattern).

    Використовується для поетапного створення складних об’єктів TrainingPlan.
    """

    def __init__(self, name: str):
        """
        Ініціалізує будівельник з назвою плану.

        Args:
            name (str): Назва тренувального плану.
        """
        self.plan = TrainingPlan(name)

    def set_level(self, level: str):
        """
        Встановлює рівень складності плану.

        Args:
            level (str): Рівень складності (наприклад, "beginner", "intermediate").

        Returns:
            TrainingPlanBuilder: Поточний об’єкт будівельника (для метод-чейну).
        """
        self.plan.level = level
        print(f"[Builder] Level = {level}")
        return self

    def set_duration(self, minutes: int):
        """
        Встановлює тривалість тренування.

        Args:
            minutes (int): Тривалість у хвилинах.

        Returns:
            TrainingPlanBuilder: Поточний об’єкт будівельника.
        """
        self.plan.duration = minutes
        print(f"[Builder] Duration = {minutes}")
        return self

    def add_exercise(self, exercise: str):
        """
        Додає вправу до плану.

        Args:
            exercise (str): Назва вправи.

        Returns:
            TrainingPlanBuilder: Поточний об’єкт будівельника.
        """
        self.plan.exercises.append(exercise)
        print(f"[Builder] Added exercise '{exercise}'")
        return self

    def build(self) -> TrainingPlan:
        """
        Повертає готовий тренувальний план.

        Returns:
            TrainingPlan: Побудований об’єкт тренувального плану.
        """
        print(f"[Builder] Built {self.plan}")
        return self.plan
