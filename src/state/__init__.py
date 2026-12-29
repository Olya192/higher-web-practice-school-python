
from src.area import SecureArea
from src.history import SecureHistoryItem
from src.state.abc import SecureState
from src.user import SecureUser
from src.service import SecureService
from src.condition.user_logged import UserLoggedCondition
from src.action.login_action import LoginAction
from src.database import CLASSES
from src.exceptions import SecureConditionViolatedException
from src.database import STUDENT_CLASS
from src.database import JOURNAL


class SecureStateImpl(SecureState):
    """Реализация состояния"""

    def __init__(self) -> None:
        self._service = SecureService()
        self._areas: list[SecureArea] = [
            SecureArea("school", "School"),
            SecureArea("room", "Teachers Room"),
            SecureArea("cabin", "Owl Cabin"),
        ]
        for c in CLASSES:
            self._areas.append(SecureArea('class', c))
        self._history: list[SecureHistoryItem] = []
        self._logged_in: set[SecureUser] = set()

    def get_area_list(self) -> list[SecureArea]:
        return self._areas

    def get_action_history(self) -> list[SecureHistoryItem]:
        return self._history

    def get_logged_in_users(self) -> set[SecureUser]:
        return self._logged_in

    def do_action(self, user: SecureUser | None, action: str,
                  args: list[str]) -> str | None:

        if action == "A":
            login, password = args[0], args[1]
            username = LoginAction.authenticate(login, password)
            u = SecureUser(username)
            self._logged_in.add(u)
            self._history.append(SecureHistoryItem(username, "auth", "ok"))
            return username

        builder = self._service.build_action(action)
        if hasattr(builder, "with_args"):
            builder = builder.with_args(args)
        action_obj = builder.build()

        conditions = [UserLoggedCondition(user)]
        self._service.check_action(action_obj, conditions)

        if action == "E":
            area = self._resolve_area(args)
            if area.area_type == "cabin":
                for u in area.get_inside_users():
                    if "CHIEF" in u.roles:
                        raise SecureConditionViolatedException(
                            "Director is inside the cabin")
            if area.area_type == "class" and "STUDENT" in user.roles:
                own_class = STUDENT_CLASS.get(user.username)
                if own_class is None or area.name != own_class:
                    raise SecureConditionViolatedException(
                        f"Student can only enter own class {own_class}"
                    )
                has_teacher = any(
                    "TEACHER" in u.roles for u in area.get_inside_users()
                )
                if not has_teacher:
                    raise SecureConditionViolatedException(
                        "Teacher must be present in the class"
                    )
            for other in self._areas:
                other.leave(user)
            area.enter(user)
        elif action == "L":
            for area in self._areas:
                area.leave(user)
        elif action == "Q":
            self._logged_in.discard(user)
        elif action == "J":
            if "STUDENT" in user.roles:
                own_class = STUDENT_CLASS.get(user.username)
                area = next((a for a in self._areas
                            if a.area_type == "class" and a.name == own_class),
                            None)
                has_teacher = area and any(
                    "TEACHER" in u.roles for u in area.get_inside_users()
                )
                if not has_teacher:
                    raise SecureConditionViolatedException(
                        "Teacher must be present to watch journal"
                    )
                print(
                    f"Журнал класса {own_class}: {JOURNAL.get(own_class, {})}")
            elif "PARENT" in user.roles:
                child = "roo"
                print(f"Оценки {child}: {JOURNAL.get('A', {}).get(child, [])}")
            else:
                print(f"Журнал: {JOURNAL}")
        elif action == "H":
            for item in self._history:
                print(item)
        elif action == "G":
            class_name, student, grade_str = args[0], args[1], args[2]
            grade = int(grade_str)

            if grade < 1 or grade > 5:
                raise SecureConditionViolatedException(
                    f"Grade must be 1..5, got {grade}"
                )

            area = next(
                (a for a in self._areas
                if a.area_type == "class" and a.name == class_name),
                None,
            )
            if area is None:
                raise SecureConditionViolatedException(f"Unknown class {class_name}")

            if "TEACHER" in user.roles:
                has_teacher = any(
                    "TEACHER" in u.roles for u in area.get_inside_users()
                )
                if not has_teacher:
                    raise SecureConditionViolatedException(
                        "Teacher must be in the class to edit journal"
                    )

            from src.database import JOURNAL
            if student not in JOURNAL.get(class_name, {}):
                raise SecureConditionViolatedException(
                    f"Student {student} not found in class {class_name} journal"
                )

            JOURNAL[class_name][student].append(grade)
            print(f"Grade {grade} added to {student} in class {class_name}")

        self._history.append(SecureHistoryItem(
            user.username if user else None, action, "ok"
        ))
        return None

    def _resolve_area(self, args: list[str]) -> SecureArea:
        num = int(args[0])
        if num == 1:
            return self._areas[0]
        if num == 2:
            return self._areas[1]
        if num == 3:
            return self._areas[2]
        # 4 + буква класса
        letter = args[1]
        for area in self._areas:
            if area.area_type == "class" and area.name == letter:
                return area
        raise ValueError(f"Unknown area: {args}")
