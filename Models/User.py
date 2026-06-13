from peewee import *
from Connection.connect import db


class User(Model):
    login = CharField(max_length=50, unique=True)
    password = CharField(max_length=255)
    date_auth = DateTimeField(null=True)
    blocked = BooleanField(default=False)
    failed_attempts = IntegerField(default=0)
    role = CharField(max_length=20, choices=[
        ('admin', 'Администратор'),
        ('user', 'Пользователь'),
    ], default='user')

    class Meta:
        database = db
        table_name = 'users'


# Создание таблицы и admin пользователя
if __name__ == '__main__':
    if not db.table_exists('users'):
        db.create_tables([User])
        print("Таблица users создана")
        from bcrypt import hashpw, gensalt

        admin_password = hashpw('admin'.encode('utf-8'), gensalt()).decode('utf-8')
        User.create(login='admin', password=admin_password, role='admin')
        print("Создан admin: login=admin, password=admin")