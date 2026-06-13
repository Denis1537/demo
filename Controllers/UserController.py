from Models.User import User
from bcrypt import hashpw, gensalt, checkpw
from datetime import datetime, timedelta


class UserController:

    @staticmethod
    def registration(login: str, password: str, role='user') -> dict:
        try:
            if User.get_or_none(login=login):
                return {'success': False, 'message': 'Логин уже занят', 'user': None}
            hash_pwd = hashpw(password.encode('utf-8'), gensalt()).decode('utf-8')
            user = User.create(login=login, password=hash_pwd, role=role)
            return {'success': True, 'message': 'Пользователь создан', 'user': user}
        except Exception as e:
            return {'success': False, 'message': str(e), 'user': None}

    @staticmethod
    def auth(login: str, password: str) -> dict:
        try:
            user = User.get_or_none(login=login)
            if not user:
                return {'success': False, 'message': 'Неверный логин или пароль', 'user': None}

            if user.blocked:
                return {'success': False, 'message': 'Вы заблокированы. Обратитесь к администратору', 'user': None}

            if not checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
                user.failed_attempts += 1
                if user.failed_attempts >= 3:
                    user.blocked = True
                    user.save()
                    return {'success': False, 'message': 'Вы заблокированы (3 неудачные попытки)', 'user': None}
                user.save()
                return {'success': False, 'message': 'Неверный логин или пароль', 'user': None}

            # успешный вход
            user.failed_attempts = 0
            user.date_auth = datetime.now()
            user.save()

            # проверка: не прошло ли 30 дней
            if user.date_auth < datetime.now() - timedelta(days=30):
                user.blocked = True
                user.save()
                return {'success': False, 'message': 'Вы заблокированы (не входили более месяца)', 'user': None}

            return {'success': True, 'message': 'Вы успешно авторизовались', 'user': user}
        except Exception as e:
            return {'success': False, 'message': str(e), 'user': None}

    @staticmethod
    def get():
        try:
            return {'success': True, 'users': User.select()}
        except Exception as e:
            return {'success': False, 'message': str(e), 'users': None}

    @staticmethod
    def update(id: int, **fields) -> dict:
        try:
            user = User.get_by_id(id)
            for key, value in fields.items():
                if key == 'password':
                    value = hashpw(value.encode('utf-8'), gensalt()).decode('utf-8')
                User.update({key: value}).where(User.id == id).execute()
            return {'success': True, 'message': 'Обновлено', 'user': User.get_by_id(id)}
        except Exception as e:
            return {'success': False, 'message': str(e), 'user': None}

    @staticmethod
    def update_password(id: int, password: str) -> dict:
        try:
            hash_pwd = hashpw(password.encode('utf-8'), gensalt()).decode('utf-8')
            User.update({User.password: hash_pwd}).where(User.id == id).execute()
            return {'success': True, 'message': 'Пароль изменен'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

    @staticmethod
    def delete(id: int) -> dict:
        try:
            User.delete().where(User.id == id).execute()
            return {'success': True, 'message': 'Пользователь удален'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

    @staticmethod
    def toggle_block(id: int) -> dict:
        try:
            user = User.get_by_id(id)
            user.blocked = not user.blocked
            user.save()
            return {'success': True, 'message': f'Блокировка: {"включена" if user.blocked else "выключена"}'}
        except Exception as e:
            return {'success': False, 'message': str(e)}