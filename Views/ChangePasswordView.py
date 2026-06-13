from tkinter import Tk, ttk
from Controllers.UserController import UserController
from bcrypt import checkpw


class ChangePasswordView(Tk):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.title('Смена пароля')
        self.geometry('400x350')
        self.resizable(False, False)

        frame = ttk.Frame(self)
        frame.pack(expand=True, padx=20, pady=20)

        ttk.Label(frame, text='Текущий пароль').pack()
        self.old_pwd = ttk.Entry(frame, width=30, show='*')
        self.old_pwd.pack(pady=5)

        ttk.Label(frame, text='Новый пароль').pack()
        self.new_pwd = ttk.Entry(frame, width=30, show='*')
        self.new_pwd.pack(pady=5)

        ttk.Label(frame, text='Подтверждение').pack()
        self.confirm_pwd = ttk.Entry(frame, width=30, show='*')
        self.confirm_pwd.pack(pady=5)

        ttk.Button(frame, text='Изменить пароль', command=self.change).pack(pady=10)

        self.message = ttk.Label(frame, text='', foreground='red')
        self.message.pack()

    def change(self):
        old = self.old_pwd.get()
        new = self.new_pwd.get()
        confirm = self.confirm_pwd.get()

        if not old or not new or not confirm:
            self.message['text'] = 'Заполните все поля'
            return

        if new != confirm:
            self.message['text'] = 'Пароли не совпадают'
            return

        if not checkpw(old.encode('utf-8'), self.user.password.encode('utf-8')):
            self.message['text'] = 'Неверный текущий пароль'
            return

        result = UserController.update_password(self.user.id, new)
        self.message['text'] = result['message']
        if result['success']:
            self.after(1500, self.go_to_auth)

    def go_to_auth(self):
        self.destroy()
        from Views.AuthView import AuthView
        AuthView()