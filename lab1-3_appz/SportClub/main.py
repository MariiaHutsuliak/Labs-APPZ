"""
Main module for SportsClub project.

Цей модуль демонструє роботу всієї системи керування спортивним клубом.
Він об’єднує різні шаблони проєктування та показує їх використання на практиці:

- **Singleton** — керування клубом (`ClubManager`)
- **Prototype** — клонування тренувальних сесій (`TrainingSession.clone`)
- **Factory** — створення різних типів членства (`ConcreteMembershipFactory`)
- **Abstract Factory** — створення обладнання для спортзалу (`SmallGymEquipmentFactory`)
- **Builder** — формування тренувальних планів (`TrainingPlanBuilder`)
- **Object Pool** — повторне використання обладнання (`EquipmentPool`)

Сценарій демонструє:
1. Створення учасників клубу та тренера.
2. Реєстрацію та клонування тренувальних сесій.
3. Створення і опис типів членства.
4. Формування тренувального плану.
5. Демонстрацію пулу обладнання.
"""

from club_manager import ClubManager
from coach import Coach
from equipment import SmallGymEquipmentFactory, EquipmentPool
from member import Member
from membership import ConcreteMembershipFactory
from training_plan import TrainingPlanBuilder
from training_session import TrainingSession

if __name__ == '__main__':
    # === Singleton: створення єдиного менеджера клубу ===
    manager = ClubManager()

    # === Створення учасників клубу та тренера ===
    alice = Member(1, 'Alice Smith')
    bob = Member(2, 'Bob Johnson')
    coach_john = Coach(1, 'John Doe', specialization='Yoga')

    manager.register_member(alice)
    manager.register_member(bob)
    manager.coaches[coach_john.coach_id] = coach_john

    # === Prototype: створення базової сесії та клонування ===
    base_session = TrainingSession(1, 'Morning Circuit', coach=coach_john)
    base_session.add_exercise('Jumping')
    base_session.add_exercise('Push Ups')
    base_session.add_exercise('Running')
    base_session.add_participant(alice)

    # Клонування сесії з новим ID та додавання іншого учасника
    cloned_session = base_session.clone(new_session_id=2)
    cloned_session.add_participant(bob)

    manager.create_session(base_session)
    manager.create_session(cloned_session)

    # === Factory: створення типів членства ===
    m_factory = ConcreteMembershipFactory()
    m1 = m_factory.create_membership('standard')
    m2 = m_factory.create_membership('premium')
    m1.describe()
    m2.describe()

    # === Abstract Factory: створення обладнання ===
    small_factory = SmallGymEquipmentFactory()
    treadmill = small_factory.create_treadmill(10)
    bench = small_factory.create_bench(11)

    manager.add_equipment(treadmill)
    manager.add_equipment(bench)

    # === Builder: побудова тренувального плану ===
    builder = TrainingPlanBuilder('Strength Boost')
    plan = (builder.set_level('intermediate')
            .set_duration(60)
            .add_exercise('Squats')
            .add_exercise('Deadlifts')
            .build())
    print(f"[main] Training plan ready: {plan}")

    # === Object Pool: використання пулу обладнання ===
    pool = EquipmentPool(small_factory, pre_create=2, category='cardio')

    # Отримуємо обладнання з пулу, використовуємо його та повертаємо
    e1 = pool.acquire()
    e1.use(alice)
    pool.release(e1)

    e2 = pool.acquire()
    e2.use(bob)
    pool.release(e2)
