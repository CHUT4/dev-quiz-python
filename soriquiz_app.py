import tkinter.messagebox as messagebox

import customtkinter as ctk
from PIL import Image, ImageDraw


COLORS = {
    "background": "#F7FAF8",
    "surface": "#FFFFFF",
    "surface_low": "#F1F4F2",
    "surface_hover": "#EBEFED",
    "primary": "#00523C",
    "primary_hover": "#1B6B52",
    "text": "#181C1B",
    "text_muted": "#3F4944",
    "border": "#BEC9C2",
    "error": "#BA1A1A",
    "error_hover": "#FFDAD6",
}

TRANSLATIONS = {
    "en": {
        "subtitle": "Korean Music & Pop Culture Quiz",
        "play": "Play Quiz",
        "add": "Add Quiz",
        "list": "Quiz List",
        "score": "Check Score",
        "exit": "Exit",
        "selected": '"{label}" selected. This screen will be added next.',
        "exit_title": "Exit 뭐게 Quiz",
        "exit_confirm": "Are you sure you want to exit?",
    },
    "ko": {
        "subtitle": "한국 음악 & 대중문화 퀴즈",
        "play": "퀴즈 풀기",
        "add": "퀴즈 추가",
        "list": "퀴즈 목록",
        "score": "점수 확인",
        "exit": "종료",
        "selected": '"{label}" 메뉴가 선택되었습니다. 다음 단계에서 화면을 추가합니다.',
        "exit_title": "뭐게 Quiz 종료",
        "exit_confirm": "앱을 종료할까요?",
    },
}

MENU_ITEMS = ("play", "add", "list", "score", "exit")


class SoriQuizApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.language = "en"
        self.menu_buttons = {}
        self.menu_icons = {}

        self.title("뭐게 Quiz")
        self.geometry("900x760")
        self.minsize(720, 680)
        self.configure(fg_color=COLORS["background"])
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_menu()
        self._apply_language()

    def _build_menu(self):
        card = ctk.CTkFrame(
            self,
            width=460,
            height=630,
            corner_radius=16,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        card.grid(row=0, column=0, padx=24, pady=24)
        card.grid_propagate(False)
        card.grid_columnconfigure(0, weight=1)

        language_bar = ctk.CTkFrame(card, fg_color="transparent")
        language_bar.pack(fill="x", padx=28, pady=(28, 16))

        self.language_buttons = {}
        for language, label in (("en", "EN"), ("ko", "한국어")):
            button = ctk.CTkButton(
                language_bar,
                text=label,
                width=68,
                height=32,
                corner_radius=16,
                font=ctk.CTkFont(size=12, weight="bold"),
                command=lambda selected=language: self._set_language(selected),
            )
            button.pack(side="right", padx=(6, 0))
            self.language_buttons[language] = button

        header = ctk.CTkFrame(card, fg_color="transparent")
        header.pack(fill="x", padx=28)

        icon = ctk.CTkFrame(
            header,
            width=52,
            height=52,
            corner_radius=10,
            fg_color=COLORS["primary"],
        )
        icon.pack(side="left", padx=(0, 14))
        icon.pack_propagate(False)
        ctk.CTkLabel(
            icon,
            text="♫",
            text_color=COLORS["surface"],
            font=ctk.CTkFont(family="Segoe UI Symbol", size=26),
        ).pack(expand=True)

        heading = ctk.CTkFrame(header, fg_color="transparent")
        heading.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(
            heading,
            text="뭐게 Quiz",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=27, weight="bold"),
            anchor="w",
        ).pack(anchor="w")
        self.subtitle_label = ctk.CTkLabel(
            heading,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.subtitle_label.pack(anchor="w", pady=(2, 0))

        button_area = ctk.CTkFrame(card, fg_color="transparent")
        button_area.pack(fill="x", padx=28, pady=(30, 0))

        for key in MENU_ITEMS:
            icon_color = (
                COLORS["surface"]
                if key == "play"
                else COLORS["error"]
                if key == "exit"
                else COLORS["primary"]
            )
            icon = self._create_menu_icon(key, icon_color)
            self.menu_icons[key] = icon
            button = ctk.CTkButton(
                button_area,
                text="",
                image=icon,
                compound="left",
                height=52,
                corner_radius=8,
                border_width=1 if key != "play" else 0,
                font=ctk.CTkFont(size=15, weight="bold"),
                anchor="center",
                command=lambda selected=key: self._on_menu_click(selected),
            )
            button.pack(fill="x", pady=5)
            self.menu_buttons[key] = button

        self.status_label = ctk.CTkLabel(
            card,
            text="",
            height=42,
            wraplength=380,
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=13),
        )
        self.status_label.pack(fill="x", padx=28, pady=(12, 0))

    def _apply_language(self):
        text = TRANSLATIONS[self.language]
        self.subtitle_label.configure(text=text["subtitle"])
        self.status_label.configure(text="")

        for key, button in self.menu_buttons.items():
            button.configure(text=text[key])
            if key == "play":
                button.configure(
                    fg_color=COLORS["primary"],
                    hover_color=COLORS["primary_hover"],
                    text_color=COLORS["surface"],
                    border_color=COLORS["primary"],
                )
            elif key == "exit":
                button.configure(
                    fg_color=COLORS["surface"],
                    hover_color=COLORS["error_hover"],
                    text_color=COLORS["error"],
                    border_color=COLORS["border"],
                )
            else:
                button.configure(
                    fg_color=COLORS["surface_low"],
                    hover_color=COLORS["surface_hover"],
                    text_color=COLORS["text"],
                    border_color=COLORS["border"],
                )

        for language, button in self.language_buttons.items():
            active = language == self.language
            button.configure(
                fg_color=COLORS["primary"] if active else COLORS["surface_low"],
                hover_color=COLORS["primary_hover"] if active else COLORS["surface_hover"],
                text_color=COLORS["surface"] if active else COLORS["text_muted"],
                border_width=0 if active else 1,
                border_color=COLORS["border"],
            )

    def _set_language(self, language):
        self.language = language
        self._apply_language()

    @staticmethod
    def _create_menu_icon(name, color):
        image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        if name == "play":
            draw.polygon(((20, 12), (52, 32), (20, 52)), fill=color)
        elif name == "add":
            draw.line((12, 32, 52, 32), fill=color, width=6)
            draw.line((32, 12, 32, 52), fill=color, width=6)
        elif name == "list":
            for y in (16, 32, 48):
                draw.ellipse((10, y - 3, 16, y + 3), fill=color)
                draw.line((25, y, 54, y), fill=color, width=5)
        elif name == "score":
            draw.rounded_rectangle((10, 34, 22, 54), radius=3, fill=color)
            draw.rounded_rectangle((26, 22, 38, 54), radius=3, fill=color)
            draw.rounded_rectangle((42, 10, 54, 54), radius=3, fill=color)
        elif name == "exit":
            draw.rectangle((12, 8, 39, 56), outline=color, width=5)
            draw.line((27, 32, 56, 32), fill=color, width=5)
            draw.line((46, 22, 56, 32, 46, 42), fill=color, width=5)

        return ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=(20, 20),
        )

    def _on_menu_click(self, key):
        if key == "exit":
            text = TRANSLATIONS[self.language]
            if messagebox.askyesno(
                text["exit_title"],
                text["exit_confirm"],
                parent=self,
            ):
                self.destroy()
            return

        label = TRANSLATIONS[self.language][key]
        message = TRANSLATIONS[self.language]["selected"].format(label=label)
        self.status_label.configure(text=message)


if __name__ == "__main__":
    SoriQuizApp().mainloop()
