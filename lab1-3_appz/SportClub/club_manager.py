import threading

class ClubManager:
    """
    Singleton-клас для управління спортивним клубом.
    Відповідає за зберігання та керування:
    - учасниками клубу
    - тренерами
    - обладнанням
    - тренувальними сесіями
    """

    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        """
        Забезпечує створення тільки одного екземпляра класу (патерн Singleton).
        Використовує блокування для потокобезпечності.
        """
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """
        Ініціалізує менеджер клубу.
        Створює словники для членів, тренерів, обладнання та сесій.
        """
        if getattr(self, '_initialized', False):
            return
        self.members = {}
        self.coaches = {}
        self.equipment_catalog = {}
        self.sessions = {}
        self._initialized = True
        print('[ClubManager] Singleton instance created')

    def register_member(self, member):
        """
        Реєструє нового члена клубу.

        :param member: Об'єкт класу Member
        """
        self.members[member.member_id] = member
        print(f'[ClubManager] Registered {member}')

    def add_equipment(self, equipment):
        """
        Додає нове обладнання в каталог.

        :param equipment: Об'єкт класу Equipment
        """
        self.equipment_catalog[equipment.equipment_id] = equipment
        print(f'[ClubManager] Added {equipment}')

    def create_session(self, session):
        """
        Створює нову тренувальну сесію.

        :param session: Об'єкт класу Session
        """
        self.sessions[session.session_id] = session
        print(f'[ClubManager] Created {session}')
