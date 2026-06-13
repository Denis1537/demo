from tkinter import Tk, ttk, Frame, Label, Entry, Button
from Controllers.UserController import UserController


class AuthView(Tk):
    def __init__(self):
        super().__init__()
        self.title('Авторизация')
        self.geometry('400x300')
        self.resizable(False, False)

        frame = ttk.Frame(self)
        frame.pack(expand=True, padx=20, pady=20)

        ttk.Label(frame, text='Логин').pack()
        self.login_entry = ttk.Entry(frame, width=30)
        self.login_entry.pack(pady=5)

        ttk.Label(frame, text='Пароль').pack()
        self.password_entry = ttk.Entry(frame, width=30, show='*')
        self.password_entry.pack(pady=5)

        ttk.Button(frame, text='Войти', command=self.login).pack(pady=10)

        self.message = ttk.Label(frame, text='', foreground='red')
        self.message.pack()

    def login(self):
        login = self.login_entry.get()
        password = self.password_entry.get()

        if not login or not password:
            self.message['text'] = 'Заполните все поля'
            return

        result = UserController.auth(login, password)
        self.message['text'] = result['message']

        if result['success']:
            user = result['user']
            if user.role == 'admin':
                self.destroy()
                from Views.AdminView import AdminView
                AdminView()
            else:
                from Views.ChangePasswordView import ChangePasswordView
                self.destroy()
                ChangePasswordView(user)