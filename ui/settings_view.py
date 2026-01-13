import customtkinter as ctk

class SettingsView(ctk.CTkFrame):
    def __init__(self, master, on_back=None):
        super().__init__(master)
        self.on_back = on_back

        # ← Стрілочка в лівому верхньому кутку
        back_btn = ctk.CTkButton(
            self,
            text="◁",                    # просто стрілка
            font=("Segoe UI", 28, "bold"),          # великий шрифт
            width=40,
            height=40,
            corner_radius=25,            # кругла кнопка
            command=self.on_back
        )
        back_btn.place(x=15, y=15)  # точно в лівому верхньому кутку

        title = ctk.CTkLabel(
            self,
            text="Налаштування",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=20)