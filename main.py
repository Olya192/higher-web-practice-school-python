from src.exceptions import RuntimeSecureException, SecureException
from src.state import SecureStateImpl
from src.user import SecureUser


def show_state(state: SecureStateImpl, current_user: SecureUser | None) -> None:
    state_builder = '--===[ MAGIC SCHOOL ]===--\n'

    if current_user:
        state_builder += f'-- [ USER: {current_user.icon} {current_user.username} ] --\n'

    users_inside = set()

    for area in state.get_area_list():
        state_builder += f'[ {area.area_type}: {area.name} ['
        for user in area.get_inside_users():
            state_builder += f' {user.icon}'
            users_inside.add(user)
        state_builder += ' ]]\n'

    state_builder += '{{'
    for user in state.get_logged_in_users():
        if user not in users_inside:
            state_builder += f' {user.icon}'
    state_builder += ' }}\n'
    print(state_builder)


def show_login(state: SecureStateImpl) -> SecureUser | None:
    current_user = None
    login = input('Введите логин: ')
    password = input('Введите пароль: ')

    try:
        logged_user = state.do_action(None, 'A', [login, password])
        if logged_user:
            print('Logged in succesfully')
            current_user = SecureUser(logged_user)
    except (SecureException, RuntimeSecureException) as e:
        print('Secure error', str(e))

    return current_user


def show_menu() -> str | None:
    print("== [ Menu ] ==")
    print("E) Enter area:   \n     1) School ")
    print("     2) Teachers Room")
    print("     3) Owl Cabin")
    print("     4) Class A, B, C, or D")
    print("L) Leave area")
    print("J) Watch journal")
    print("H) Show action history")
    print("Q) Logout")
    print("G) Grade student: G <class> <student> <grade>")
    print()
    print("X) Exit program")
    command = input()

    if not command:
        command = None
        print('Некорректная команда, попробуйте снова...')
        return

    command_parts = command.upper().split(' ')
    match command_parts[0]:
        case 'Q':
            print('Logged out')
        case 'X':
            print('Exit')
        case 'L' | 'J' | 'H':
            if len(command_parts) > 1:
                print('Too many arguments')
                command = None
        case 'E':
            if len(command_parts) < 2:
                print('Too few arguments')
                command = None
            else:
                try:
                    area = int(command_parts[1])
                except ValueError:
                    print('Invalid area number')
                    command = None
                    return

                if area > 0 and area <= 3:
                    if len(command_parts) > 2:
                        print('Too many arguments')
                        command = None
                elif area == 4:
                    if len(command_parts) == 3:
                        if command_parts[2] not in 'ABCD':
                            print('Invalid arguments')
                            command = None
                    else:
                        print('Wrong class')
                        command = None
                else:
                    print('Wrong area')
                    command = None
        case 'G':
            if len(command_parts) != 4:
                print('Usage: G <class> <student> <grade>')
                command = None
            else:
                try:
                    int(command_parts[3])
                except ValueError:
                    print('Grade must be a number')
                    command = None

        case _:
            command = None

    return command


def show_history(state: SecureStateImpl) -> None:
    print('-- [ DAILY HISTORY ] --')
    for action in state.get_action_history():
        print(action)


def main() -> None:
    command = 'A'
    current_user = None
    state = SecureStateImpl()

    while command != 'X':
        show_state(state, current_user)

        if current_user is None:
            current_user = show_login(state)
        else:
            command = show_menu()
            if command is None:
                continue

            command_parts = command.split(' ')
            command_args = command_parts[1:]

            try:
                state.do_action(current_user, command_parts[0], command_args)
            except (SecureException, RuntimeSecureException) as e:
                print('Secure error', e)

            if command == 'Q':
                current_user = None

    show_history(state)


if __name__ == '__main__':
    main()
