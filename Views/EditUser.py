from tkinter import Tk, ttk
from Controllers.UserController import UserController


class EditUser(Tk):
    def __init__(self, user_id):
        super().__init__()
        self.user_id = user_id
        self.title('Редактирование пользователя')
        self.geometry('400x300')

        result = UserController.get()
        user = None
        if result['success']:
            for u in result['users']:
                if u.id == user_id:
                    user = u
                    break

        frame = ttk.Frame(self)
        frame.pack(expand=True, padx=20, pady=20)

        ttk.Label(frame, text='Логин:').pack()
        self.login_entry = ttk.Entry(frame, width=30)
        self.login_entry.insert(0, user.login if user else '')
        self.login_entry.pack(pady=5)

        ttk.Label(frame, text='Новый пароль (оставьте пустым):').pack()
        self.pwd_entry = ttk.Entry(frame, width=30, show='*')
        self.pwd_entry.pack(pady=5)

        ttk.Label(frame, text='Роль:').pack()
        self.role_var = ttk.Combobox(frame, values=['user', 'admin'], width=27)
        self.role_var.set(user.role if user else 'user')
        self.role_var.pack(pady=5)

        ttk.Button(frame, text='Сохранить', command=self.save).pack(pady=5)
        ttk.Button(frame, text='Удалить', command=self.delete_user).pack(pady=5)
        ttk.Button(frame, text='Назад', command=self.back).pack(pady=5)

        self.message = ttk.Label(frame, text='', foreground='red')
        self.message.pack()

    def save(self):
        login = self.login_entry.get()
        password = self.pwd_entry.get()
        role = self.role_var.get()

        if not login:
            self.message['text'] = 'Логин не может быть пустым'
            return

        update_data = {'login': login, 'role': role}
        if password:
            update_data['password'] = password

        result = UserController.update(self.user_id, **update_data)
        self.message['text'] = result['message']
        if result['success']:
            self.after(1500, self.back)

    def delete_user(self):
        result = UserController.delete(self.user_id)
        self.message['text'] = result['message']
        if result['success']:
            self.after(1500, self.back)

    def back(self):
        self.destroy()
        from Views.AdminView import AdminView
        AdminView()

if __name__ == '__main__':
    app = EditUser()
    app.mainloop()