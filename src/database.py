USERS = [
    "pooh", "piglet", "tigger", "eeyore", "kanga", "roo", "rabbit", "owl", "robin"
]

PASSWORDS = [
    "1!", "2@", "3#", "4$", "??", "5%", "6^", "7&", "**"
]

USER_ICONS = {
    "pooh": "🐻",
    "piglet": "🐷",
    "tigger": "🐯",
    "eeyore": "🐴",
    "kanga": "🦘",
    "roo": "🐭",
    "rabbit": "🐰",
    "owl": "🦉",
    "robin": "🧒"
}

ROLES = [
    "ADMIN", "CHIEF", "TEACHER", "GUARD", "STUDENT", "PARENT"
]

USER_ROLES = [
    ["GUARD"],
    ["TEACHER"],
    ["TEACHER"],
    ["TEACHER"],
    ["PARENT"],
    ["STUDENT"],
    ["TEACHER"],
    ["CHIEF"],
    ["ADMIN"]
]

ACTIONS = [
    "enter", "leave", "watch", "edit"
]

AREA = [
    "school", "room", "cabin", "class"
]

CLASSES = [
    "A", "B", "C", "D"
]

DATA = [
    "journal"
]

ROLE_ACTIONS = [
    ["ADMIN", "enter", "leave", "watch", "edit"],
    ["CHIEF", "enter", "leave", "watch"],
    ["TEACHER", "enter:school", "leave", "enter:room", "enter:class", "enter:cabin?", "watch:journal", "edit:journal"],
    ["GUARD", "enter:school", "leave:school"],
    ["STUDENT", "enter:school", "enter:class?", "leave", "watch:journal?"],
    ["PARENT", "enter:school", "leave", "watch:journal?"]
]

STUDENT_CLASS = {
    "roo": "A",
}

PARENT_CHILD = {
    "kanga": "roo",
}

JOURNAL = {
    "A": {
        "roo": [5, 4, 5],
        "piglet": [4, 4, 3],
    },
    "B": {
        "tigger": [5, 5, 5],
    },
}
