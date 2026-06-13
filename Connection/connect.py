from peewee import *

db = MySQLDatabase(
    'demo',              # имя твоей БД
    host='127.0.0.1',    # локальный сервер
    port=3306,
    user='root',
    password='',
    charset='utf8'
)

print(db.connect())