class Member:
    """
    Клас, що представляє члена спортивного клубу.

    Attributes:
        member_id (int): Унікальний ідентифікатор члена клубу.
        name (str): Ім’я члена.
        membership_type (str): Тип членства (наприклад, "standard", "premium").
    """

    def __init__(self, member_id: int, name: str, membership_type: str = "standard"):
        """
        Ініціалізація нового члена клубу.

        Args:
            member_id (int): Унікальний ID члена.
            name (str): Ім’я члена.
            membership_type (str, optional): Тип членства. За замовчуванням "standard".
        """
        self.member_id = member_id
        self.name = name
        self.membership_type = membership_type

    def attend_session(self, session_id: int):
        """
        Симулює відвідування тренувальної сесії.

        Args:
            session_id (int): Ідентифікатор сесії.
        """
        print(f"[Member] {self.name} is attending session #{session_id}")

    def __str__(self) -> str:
        """
        Повертає строкове представлення об’єкта.

        Returns:
            str: Текстове представлення члена клубу.
        """
        return f"Member(id={self.member_id}, name={self.name}, membership={self.membership_type})"
