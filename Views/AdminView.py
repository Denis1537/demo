from tkinter import Tk, ttk, Frame, BOTH, END
from Controllers.UserController import UserController


class AdminView(Tk):
    def __init__(self):
        super().__init__()
        self.title('Панель администратора')
        self.geometry('800x500')

        # Форма добавления
        add_frame = ttk.LabelFrame(self, text='Добавить пользователя')
        add_frame.pack(fill='x', padx=10, pady=5)

        ttk.Label(add_frame, text='Логин:').grid(row=0, column=0, padx=5, pady=5)
        self.login_entry = ttk.Entry(add_frame, width=20)
        self.login_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text='Пароль:').grid(row=0, column=2, padx=5, pady=5)
        self.pwd_entry = ttk.Entry(add_frame, width=20, show='*')
        self.pwd_entry.grid(row=0, column=3, padx=5, pady=5)

        self.role_var = ttk.Combobox(add_frame, values=['user', 'admin'], width=10)
        self.role_var.set('user')
        self.role_var.grid(row=0, column=4, padx=5, pady=5)

        ttk.Button(add_frame, text='Добавить', command=self.add_user).grid(row=0, column=5, padx=5, pady=5)

        # Таблица
        self.tree = ttk.Treeview(self, columns=('id', 'login', 'role', 'blocked'), show='headings')
        self.tree.heading('id', text='ID')
        self.tree.heading('login', text='Логин')
        self.tree.heading('role', text='Роль')
        self.tree.heading('blocked', text='Заблокирован')
        self.tree.column('id', width=50)
        self.tree.column('login', width=150)
        self.tree.column('role', width=100)
        self.tree.column('blocked', width=100)
        self.tree.pack(fill=BOTH, expand=True, padx=10, pady=5)

        ttk.Button(self, text='Обновить', command=self.load_users).pack(pady=5)

        self.bind('<Double-1>', self.edit_user)
        self.load_users()

    def add_user(self):
        login = self.login_entry.get()
        password = self.pwd_entry.get()
        role = self.role_var.get()

        if login and password:
            result = UserController.registration(login, password, role)
            if result['success']:
                self.login_entry.delete(0, END)
                self.pwd_entry.delete(0, END)
                self.load_users()

    def load_users(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        result = UserController.get()
        if result['success']:
            for user in result['users']:
                self.tree.insert('', END, values=(
                    user.id, user.login, user.role, 'Да' if user.blocked else 'Нет'
                ))

    def edit_user(self, event):
        selected = self.tree.selection()
        if selected:
            user_id = self.tree.item(selected[0])['values'][0]
            self.destroy()
            from Views.EditUser import EditUser
            EditUser(user_id)

if __name__ == '__main__':
    app = AdminView()
    app.mainloop()