import customtkinter as ctk
from ui.main_view import MainView
from ui.settings_view import SettingsView
from ui.library_view import LibraryView
from ui.progress_view import ProgressView
from ui.create_module_view import CreateModuleView


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("La Mova")
        self.geometry("600x400")

        self.current_view = None
        self.show_main_view()

    def clear_view(self):
        if self.current_view is not None:
            self.current_view.destroy()
            self.current_view = None

    def show_main_view(self):
        self.clear_view()
        self.current_view = MainView(
            master=self,
            on_settings=self.show_settings_view,
            on_library = self.show_library_view,
            on_progress = self.show_progress_view
        )
        self.current_view.pack(fill="both", expand=True)

    def show_settings_view(self):
        self.clear_view()
        self.current_view = SettingsView(
            master=self,
            on_back=self.show_main_view
        )
        self.current_view.pack(fill="both", expand=True)

    def show_library_view(self):
        self.clear_view()
        self.current_view = LibraryView(
            master=self,
            on_back=self.show_main_view,
            on_create=self.show_create_module_view
        )
        self.current_view.pack(fill="both", expand=True)

    def show_progress_view(self):
        self.clear_view()
        self.current_view = ProgressView(
            master=self,
            on_back=self.show_main_view
        )
        self.current_view.pack(fill="both", expand=True)

    def show_create_module_view(self):
        self.clear_view()
        self.current_view = CreateModuleView(
            master=self,
            on_back=self.show_library_view
        )
        self.current_view.pack(fill="both", expand=True)