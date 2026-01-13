import customtkinter as ctk

class LibraryView(ctk.CTkFrame):
    def __init__(self, master, on_back=None, on_create=None):
        super().__init__(master)
        self.on_back = on_back
        self.on_create = on_create

        title = ctk.CTkLabel(
            self,
            text="Бібліотека",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=20)
        
        back_btn = ctk.CTkButton(
            self,
            text="◁",
            font=("Segoe UI", 28, "bold"),
            width=40,
            height=40,
            corner_radius=25,
            command=self.on_back
        )
        back_btn.place(x=15, y=15)

        add_btn = ctk.CTkButton(
            self,
            text="+",
            font=("Segoe UI", 28, "bold"),
            width=400,
            height=40,
            command=self.on_create
        )
        add_btn.pack(pady=20)

