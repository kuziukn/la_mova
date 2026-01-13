import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import os

class CreateModuleView(ctk.CTkFrame):
    def __init__(self, master, on_back=None, on_add_word=None, on_import=None):
        super().__init__(master)
        self.on_back = on_back          # назад у бібліотеку
        self.on_add_word = on_add_word        # перехід на створення слова
        self.on_import = on_import            # імпорт з .txt (можна передати або реалізувати тут)

        self.create_widgets()

    def create_widgets(self):
        # ← Стрілочка назад
        back_btn = ctk.CTkButton(
            self,
            text="◁",
            font=("Segoe UI", 28, "bold"),
            width=40, height=40,
            corner_radius=25,
            fg_color="transparent",
            hover_color=("#f0f0f0", "#333333"),
            command=self.on_back
        )
        back_btn.place(x=15, y=15)

        # Заголовок
        title = ctk.CTkLabel(
            self,
            text="Нова колода",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(pady=(60, 20))

        # Поле для назви колоди
        name_frame = ctk.CTkFrame(self, fg_color="transparent")
        name_frame.pack(pady=10, padx=50, fill="x")

        ctk.CTkLabel(
            name_frame,
            text="Назва колоди:",
            font=("Segoe UI", 16)
        ).pack(anchor="w", padx=10)

        self.name_entry = ctk.CTkEntry(
            name_frame,
            placeholder_text="Наприклад: Італійська A1, Німецька B2...",
            font=("Segoe UI", 16),
            height=50,
            corner_radius=12
        )
        self.name_entry.pack(fill="x", padx=10, pady=(5, 20))

        # Кнопка "Додати слово"
        add_word_btn = ctk.CTkButton(
            self,
            text="＋ Додати слово",
            font=("Segoe UI Semibold", 18),
            height=60,
            corner_radius=16,
            fg_color="#10b981",
            hover_color="#059669",
            command=self.on_add_word or self.show_coming_soon
        )
        add_word_btn.pack(pady=12, padx=50, fill="x")

        # Кнопка "Імпорт з .txt"
        import_btn = ctk.CTkButton(
            self,
            text="Імпорт з файлу (.txt)",
            font=("Segoe UI Semibold", 18),
            height=60,
            corner_radius=16,
            fg_color="#6366f1",
            hover_color="#4f46e5",
            command=self.import_from_txt
        )
        import_btn.pack(pady=12, padx=50, fill="x")

        # Підказка формату
        hint = ctk.CTkLabel(
            self,
            text="Формат: слово = переклад\nприклад: ciao = привіт",
            font=("Segoe UI", 12),
            text_color="gray60"
        )
        hint.pack(pady=(20, 0))

    def show_coming_soon(self):
        messagebox.showinfo("Скоро!", "Створення окремого слова — у розробці!")

    def import_from_txt(self):
        file_path = filedialog.askopenfilename(
            title="Оберіть .txt файл з картками",
            filetypes=[("Текстові файли", "*.txt"), ("Всі файли", "*.*")]
        )
        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                lines = [line.strip() for line in f.readlines() if "=" in line]

            cards = []
            for line in lines:
                if "=" in line:
                    foreign, translation = line.split("=", 1)
                    cards.append({"foreign": foreign.strip(), "translation": translation.strip()})

            # Отримуємо назву колоди
            deck_name = self.name_entry.get().strip()
            if not deck_name:
                deck_name = os.path.basename(file_path).replace(".txt", "")

            # Тут ти збережеш колоду (наприклад у JSON або SQLite)
            self.save_deck(deck_name, cards)

            messagebox.showsuccess(
                "Успіх!",
                f"Імпортовано {len(cards)} карток!\nКолода: {deck_name}"
            )
            self.on_back()  # назад у бібліотеку

        except Exception as e:
            messagebox.showerror("Помилка", f"Не вдалося імпортувати:\n{e}")

    def save_deck(self, name, cards):
        # Тут ти реалізуєш збереження (наприклад у папку decks/)
        import json
        os.makedirs("decks", exist_ok=True)
        with open(f"decks/{name}.json", "w", encoding="utf-8") as f:
            json.dump({"name": name, "cards": cards}, f, ensure_ascii=False, indent=2)