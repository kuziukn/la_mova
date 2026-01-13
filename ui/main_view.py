import customtkinter as ctk

class MainView(ctk.CTkFrame):
    def __init__(self, master, on_library=None, on_progress=None, on_settings=None):
        super().__init__(master)

        self.on_library = on_library
        self.on_progress = on_progress
        self.on_settings = on_settings

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(self, text="La Mova", font=("Segoe Script", 36, "bold"))
        title.pack(pady=20)

        library_btn = ctk.CTkButton(self, text="Бібліотека", font=("Segoe UI", 14, "bold"), command=self.on_library)
        library_btn.pack(pady=10)

        progress_btn = ctk.CTkButton(self, text="Прогрес", font=("Segoe UI", 14, "bold"), command=self.on_progress)
        progress_btn.pack(pady=10)

        settings_btn = ctk.CTkButton(self, text="Налаштування", font=("Segoe UI", 14, "bold"), command=self.on_settings)
        settings_btn.pack(pady=10)
