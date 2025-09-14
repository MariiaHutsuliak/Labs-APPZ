import copy

class TrainingSession:
    """
    Клас, що представляє тренувальну сесію в спортклубі.

    Attributes:
        session_id (int): Унікальний ідентифікатор сесії.
        title (str): Назва тренувальної сесії.
        coach (Coach, optional): Тренер, який проводить сесію.
        participants (list): Список учасників (Member), які відвідують сесію.
        exercises (list): Список вправ, що виконуються на сесії.
    """

    def __init__(self, session_id: int, title: str, coach=None):
        """
        Ініціалізує нову тренувальну сесію.

        Args:
            session_id (int): Унікальний ID сесії.
            title (str): Назва сесії.
            coach (Coach, optional): Тренер сесії. За замовчуванням None.
        """
        self.session_id = session_id
        self.title = title
        self.coach = coach
        self.participants = []
        self.exercises = []

    def add_participant(self, member):
        """
        Додає учасника до тренувальної сесії.

        Args:
            member (Member): Об’єкт учасника, який потрібно додати.
        """
        print(f"[TrainingSession] Added {member} to '{self.title}'")
        self.participants.append(member)

    def add_exercise(self, exercise: str):
        """
        Додає вправу до сесії.

        Args:
            exercise (str): Назва вправи.
        """
        print(f"[TrainingSession] Added exercise '{exercise}'")
        self.exercises.append(exercise)

    def clone(self, new_session_id=None):
        """
        Створює глибоку копію сесії (Prototype Pattern).

        Args:
            new_session_id (int, optional): Новий ID для клонованої сесії. Якщо не задано, залишається старий.

        Returns:
            TrainingSession: Клонована сесія.
        """
        clone = copy.deepcopy(self)
        if new_session_id:
            clone.session_id = new_session_id
        print(f"[TrainingSession] Cloned session {self.session_id} - {clone.session_id}")
        return clone

    def __repr__(self) -> str:
        """
        Повертає строкове представлення сесії.

        Returns:
            str: Текстове представлення об’єкта.
        """
        return f"TrainingSession(id={self.session_id}, title='{self.title}')"
