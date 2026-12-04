import tkinter as tk
import tkinter.messagebox as messagebox

import customtkinter as ctk
from PIL import Image, ImageDraw

from quiz import QuizGame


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

ADD_QUIZ_TEXT = {
    "en": {
        "back": "Main Menu",
        "title": "Create New Quiz",
        "badge": "Quiz Editor",
        "draft_title": "Quiz Question List",
        "draft_count": "0 Questions",
        "draft_empty": "No questions saved yet. Add a question below.",
        "type_title": "Question Type",
        "type_description": "Choose a format: standard question, song/music, or guess the image.",
        "type_text": "Standard",
        "type_audio": "Song / Music",
        "type_image": "Guess Image",
        "details_title": "Question & Media Details",
        "audio_file": "Audio File (.mp3 / .wav)",
        "image_file": "Image File (.jpg / .png)",
        "no_file": "No file selected",
        "choose_audio": "Choose Audio File",
        "choose_image": "Choose Image File",
        "prompt": "Question Text",
        "prompt_placeholder": "Example: Which K-Pop song is playing in this clip?",
        "choices": "Answer Choices",
        "choices_hint": "Mark one correct answer",
        "option": "Option",
        "save_question": "Save Question",
        "save_quiz": "Save Quiz",
        "quiz_name": "Quiz Name",
        "quiz_name_placeholder": "e.g. 3rd Gen K-Pop Special",
        "author": "Author",
        "author_placeholder": "e.g. Minji / @seoulbeats",
        "tags": "Quiz Tags",
        "tags_placeholder": "e.g. K-Pop, Gen 3, Guess Song",
        "cover": "Quiz Image",
        "upload": "Upload Image",
        "cancel": "Back",
        "prototype_notice": "This screen is a visual prototype. Data is not saved yet.",
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "새 퀴즈 만들기",
        "badge": "퀴즈 편집기",
        "draft_title": "퀴즈 문제 목록",
        "draft_count": "0문제",
        "draft_empty": "저장된 문제가 아직 없습니다. 아래에서 문제를 추가하세요.",
        "type_title": "문제 유형",
        "type_description": "일반 문제, 노래/음악, 이미지 맞히기 중 하나를 선택하세요.",
        "type_text": "일반 문제",
        "type_audio": "노래 / 음악",
        "type_image": "이미지 맞히기",
        "details_title": "문제 및 미디어 정보",
        "audio_file": "오디오 파일 (.mp3 / .wav)",
        "image_file": "이미지 파일 (.jpg / .png)",
        "no_file": "선택된 파일 없음",
        "choose_audio": "오디오 파일 선택",
        "choose_image": "이미지 파일 선택",
        "prompt": "문제 내용",
        "prompt_placeholder": "예: 이 클립에서 재생되는 K-Pop 곡은 무엇일까요?",
        "choices": "보기 선택지",
        "choices_hint": "정답 1개를 선택하세요",
        "option": "보기",
        "save_question": "문제 저장",
        "save_quiz": "퀴즈 저장",
        "quiz_name": "퀴즈 이름",
        "quiz_name_placeholder": "예: 3세대 K-Pop 특집",
        "author": "제작자",
        "author_placeholder": "예: Minji / @seoulbeats",
        "tags": "퀴즈 태그",
        "tags_placeholder": "예: K-Pop, 3세대, 노래 맞히기",
        "cover": "퀴즈 이미지",
        "upload": "이미지 업로드",
        "cancel": "뒤로",
        "prototype_notice": "화면 미리보기입니다. 입력한 데이터는 아직 저장되지 않습니다.",
    },
}

PLAY_QUIZ_TEXT = {
    "en": {
        "back": "Main Menu",
        "progress": "Question {current} / {total}",
        "complete": "Quiz Complete",
        "no_questions_progress": "Question 0 / 0",
        "score": "Score: {score}",
        "badge": "K-Pop Quiz",
        "audio_title": "Audio Preview",
        "audio_description": "Audio playback is not available for these questions yet.",
        "audio_ready": "No audio track is attached to this question.",
        "audio_unavailable": "Audio is not available for this question.",
        "play_audio": "Play Audio",
        "choose_hint": "Choose one of the four answers above.",
        "correct_feedback": "Correct!",
        "incorrect_feedback": "Incorrect. Correct answer: {answer}",
        "next": "Next Question",
        "finish": "See Results",
        "no_questions": "There are no questions available to play.",
        "result_title": "Quiz Complete!",
        "result_score": "Your Score: {score} / {total}",
        "best_score": "Best Score: {score} / {total}",
        "new_best": "New best score saved!",
        "no_new_best": "Your best score is still {score}. Keep playing!",
        "save_failed_title": "Score Not Saved",
        "save_failed": "Could not save your score to state.json. Check the file and try again.",
        "save_failed_result": "Your new best score could not be saved.",
        "replay": "Play Again",
        "result_back": "Main Menu",
    },
    "ko": {
        "back": "메인 메뉴",
        "progress": "문제 {current} / {total}",
        "complete": "퀴즈 완료",
        "no_questions_progress": "문제 0 / 0",
        "score": "점수: {score}",
        "badge": "K-Pop 퀴즈",
        "audio_title": "오디오 미리보기",
        "audio_description": "이 문제에는 아직 오디오 재생 기능이 없습니다.",
        "audio_ready": "첨부된 오디오 트랙이 없습니다.",
        "audio_unavailable": "이 문제에는 재생할 오디오가 없습니다.",
        "play_audio": "오디오 재생",
        "choose_hint": "위의 네 가지 보기 중 하나를 선택하세요.",
        "correct_feedback": "정답입니다!",
        "incorrect_feedback": "오답입니다. 정답: {answer}",
        "next": "다음 문제",
        "finish": "결과 보기",
        "no_questions": "플레이할 문제가 없습니다.",
        "result_title": "퀴즈 완료!",
        "result_score": "내 점수: {score} / {total}",
        "best_score": "최고 점수: {score} / {total}",
        "new_best": "새 최고 점수가 저장되었습니다!",
        "no_new_best": "최고 점수는 {score}점입니다. 다시 도전해 보세요!",
        "save_failed_title": "점수를 저장하지 못했습니다",
        "save_failed": "state.json에 점수를 저장할 수 없습니다. 파일을 확인한 후 다시 시도하세요.",
        "save_failed_result": "새 최고 점수를 저장하지 못했습니다.",
        "replay": "다시 하기",
        "result_back": "메인 메뉴",
    },
}

QUIZ_LIST_TEXT = {
    "en": {
        "back": "Main Menu",
        "title": "Quiz List",
        "badge": "Collection",
        "subtitle": "Select a quiz below to view details and start playing.",
        "author": "Author:",
        "detail_title": "Quiz Details",
        "tags": "Quiz Tags",
        "detail_back": "Back",
        "detail_play": "Play Quiz",
        "delete": "Delete Quiz",
        "delete_title": "Delete Quiz?",
        "delete_confirm": 'Delete "{name}" permanently?',
        "delete_success": '"{name}" deleted from the collection.',
        "delete_failure": "Could not save state.json. The quiz was not deleted.",
        "empty": "There are no quiz collections yet.",
        "play_notice": "Starting a quiz is not connected yet.",
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "퀴즈 목록",
        "badge": "컬렉션",
        "subtitle": "아래에서 퀴즈를 선택해 상세 정보를 확인하고 시작하세요.",
        "author": "제작자:",
        "detail_title": "퀴즈 상세 정보",
        "tags": "퀴즈 태그",
        "detail_back": "뒤로",
        "detail_play": "퀴즈 시작",
        "delete": "퀴즈 삭제",
        "delete_title": "퀴즈 삭제",
        "delete_confirm": '"{name}" 퀴즈를 영구적으로 삭제하시겠습니까?',
        "delete_success": '"{name}" 퀴즈가 컬렉션에서 삭제되었습니다.',
        "delete_failure": "state.json 저장에 실패했습니다. 퀴즈는 삭제되지 않았습니다.",
        "empty": "퀴즈 컬렉션이 없습니다.",
        "play_notice": "퀴즈 시작 기능은 아직 연결되지 않았습니다.",
    },
}

SCOREBOARD_TEXT = {
    "en": {
        "back": "Main Menu",
        "title": "Scoreboard",
        "badge": "Rankings",
        "top": "Top Ranks",
        "other": "Other Ranks",
        "unit": "Pts",
        "sample_note": (
            "Demo rankings only. Real score data is not connected yet."
        ),
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "점수판",
        "badge": "순위",
        "top": "상위 랭킹",
        "other": "기타 순위",
        "unit": "점",
        "sample_note": (
            "현재는 예시 순위입니다. 실제 퀴즈 점수 데이터는 아직 연결되지 않았습니다."
        ),
    },
}

SAMPLE_RANKS = (
    {"name": "Haechan", "score": 100},
    {"name": "Minji", "score": 90},
    {"name": "Joon", "score": 80},
    {"name": "Sora", "score": 70},
    {"name": "Doyoung", "score": 60},
    {"name": "Nadia", "score": 50},
)


class SoriQuizApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.language = "en"
        self.menu_buttons = {}
        self.menu_icons = {}
        self.active_screen = None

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
        self.menu_frame = card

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
        if key == "play":
            self._open_play_quiz()
            return

        if key == "add":
            self._open_add_quiz()
            return

        if key == "list":
            self._open_quiz_list()
            return

        if key == "score":
            self._open_check_score()
            return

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

    def _open_add_quiz(self):
        self._open_screen(AddQuizFrame)

    def _open_play_quiz(self):
        self._open_screen(PlayQuizFrame)

    def _open_quiz_list(self):
        self._open_screen(QuizListFrame)

    def _open_check_score(self):
        self._open_screen(CheckScoreFrame)

    def _open_screen(self, screen_class):
        if self.active_screen is not None:
            self.active_screen.destroy()
        self.menu_frame.grid_remove()
        self.active_screen = screen_class(self)
        self.active_screen.grid(row=0, column=0, sticky="nsew")

    def _show_main_menu(self):
        if self.active_screen is not None:
            self.active_screen.destroy()
            self.active_screen = None
        self.menu_frame.grid()
        self.menu_frame.tkraise()


class AddQuizFrame(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.question_type = "audio"
        self.correct_answer = tk.IntVar(master=self, value=1)
        self.prompt_is_placeholder = True
        self.type_buttons = {}
        self.option_entries = []

        self._build_header()
        self._build_form()
        self._build_footer()
        self._apply_language()

    def _build_header(self):
        header = ctk.CTkFrame(
            self,
            height=76,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        header.pack(fill="x")
        header.pack_propagate(False)
        header.grid_columnconfigure(1, weight=1)

        self.back_button = ctk.CTkButton(
            header,
            width=140,
            height=38,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self.app._show_main_menu,
        )
        self.back_button.grid(row=0, column=0, padx=24, pady=18, sticky="w")

        self.page_title = ctk.CTkLabel(
            header,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.page_title.grid(row=0, column=1, padx=12, pady=18)

        actions = ctk.CTkFrame(header, fg_color="transparent")
        actions.grid(row=0, column=2, padx=24, pady=16, sticky="e")
        self.page_badge = ctk.CTkLabel(
            actions,
            text="",
            height=30,
            corner_radius=15,
            fg_color="#FFDCC3",
            text_color="#4D2600",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.page_badge.pack(side="left", padx=(0, 10))

        self.language_buttons = {}
        for language, label in (("en", "EN"), ("ko", "한국어")):
            button = ctk.CTkButton(
                actions,
                text=label,
                width=54,
                height=30,
                corner_radius=15,
                font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda selected=language: self._set_language(selected),
            )
            button.pack(side="left", padx=(0, 5))
            self.language_buttons[language] = button

    def _build_form(self):
        self.scrollable = ctk.CTkScrollableFrame(
            self,
            fg_color=COLORS["background"],
            corner_radius=0,
        )
        self.scrollable.pack(fill="both", expand=True)

        content = ctk.CTkFrame(self.scrollable, fg_color="transparent")
        content.pack(fill="x", padx=36, pady=24)

        draft_card = self._create_card(content)
        draft_heading = ctk.CTkFrame(draft_card, fg_color="transparent")
        draft_heading.pack(fill="x")
        draft_heading.grid_columnconfigure(0, weight=1)
        self.draft_title = ctk.CTkLabel(
            draft_heading,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="w",
        )
        self.draft_title.grid(row=0, column=0, sticky="w")
        self.draft_count = ctk.CTkLabel(
            draft_heading,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=13, weight="bold"),
        )
        self.draft_count.grid(row=0, column=1, sticky="e")
        self.draft_empty = ctk.CTkLabel(
            draft_card,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.draft_empty.pack(fill="x", pady=(10, 0))

        type_card = self._create_card(content)
        self.type_title = ctk.CTkLabel(
            type_card,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="w",
        )
        self.type_title.pack(anchor="w")
        self.type_description = ctk.CTkLabel(
            type_card,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.type_description.pack(anchor="w", pady=(4, 14))

        type_row = ctk.CTkFrame(type_card, fg_color="transparent")
        type_row.pack(fill="x")
        for column, (kind, label_key) in enumerate(
            (
                ("text", "type_text"),
                ("audio", "type_audio"),
                ("image", "type_image"),
            )
        ):
            type_row.grid_columnconfigure(column, weight=1)
            button = ctk.CTkButton(
                type_row,
                text="",
                height=42,
                corner_radius=8,
                border_width=1,
                command=lambda selected=kind: self._set_question_type(selected),
            )
            button.grid(
                row=0,
                column=column,
                sticky="ew",
                padx=(0 if column == 0 else 6, 0 if column == 2 else 6),
            )
            self.type_buttons[kind] = (button, label_key)

        details_card = self._create_card(content)
        self.details_title = ctk.CTkLabel(
            details_card,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="w",
        )
        self.details_title.pack(anchor="w", pady=(0, 14))

        self.media_row = ctk.CTkFrame(
            details_card,
            fg_color=COLORS["surface_low"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=8,
        )
        media_text = ctk.CTkFrame(self.media_row, fg_color="transparent")
        media_text.pack(side="left", padx=14, pady=10)
        self.media_label = ctk.CTkLabel(
            media_text,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w",
        )
        self.media_label.pack(anchor="w")
        self.media_filename = ctk.CTkLabel(
            media_text,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12),
            anchor="w",
        )
        self.media_filename.pack(anchor="w", pady=(2, 0))
        self.media_button = ctk.CTkButton(
            self.media_row,
            text="",
            width=170,
            height=34,
            fg_color=COLORS["surface"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self._show_prototype_notice,
        )
        self.media_button.pack(side="right", padx=12, pady=10)

        prompt_group = ctk.CTkFrame(details_card, fg_color="transparent")
        prompt_group.pack(fill="x", pady=(16, 0))
        self.prompt_label = ctk.CTkLabel(
            prompt_group,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w",
        )
        self.prompt_label.pack(anchor="w", pady=(0, 6))
        self.prompt_input = ctk.CTkTextbox(
            prompt_group,
            height=70,
            corner_radius=8,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            wrap="word",
        )
        self.prompt_input.pack(fill="x")
        self.prompt_input.bind("<FocusIn>", self._clear_prompt_placeholder)
        self.prompt_input.bind("<FocusOut>", self._restore_prompt_placeholder)

        choices_header = ctk.CTkFrame(details_card, fg_color="transparent")
        choices_header.pack(fill="x", pady=(16, 8))
        self.choices_label = ctk.CTkLabel(
            choices_header,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w",
        )
        self.choices_label.pack(side="left")
        self.choices_hint = ctk.CTkLabel(
            choices_header,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12),
        )
        self.choices_hint.pack(side="right")

        choices_grid = ctk.CTkFrame(details_card, fg_color="transparent")
        choices_grid.pack(fill="x")
        choices_grid.grid_columnconfigure((0, 1), weight=1)
        for index in range(4):
            row, column = divmod(index, 2)
            option_card = ctk.CTkFrame(
                choices_grid,
                fg_color=COLORS["surface_low"],
                border_width=1,
                border_color=COLORS["border"],
                corner_radius=8,
            )
            option_card.grid(
                row=row,
                column=column,
                sticky="ew",
                padx=(0 if column == 0 else 6, 0 if column == 1 else 6),
                pady=5,
            )
            ctk.CTkRadioButton(
                option_card,
                text="",
                variable=self.correct_answer,
                value=index + 1,
                width=20,
                fg_color=COLORS["primary"],
                hover_color=COLORS["primary_hover"],
            ).pack(side="left", padx=(10, 6), pady=11)
            entry = ctk.CTkEntry(
                option_card,
                height=38,
                border_width=1,
                border_color=COLORS["border"],
                corner_radius=6,
                fg_color=COLORS["surface"],
                text_color=COLORS["text"],
                placeholder_text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=14),
            )
            entry.pack(side="left", fill="x", expand=True, padx=(0, 8), pady=5)
            self.option_entries.append(entry)

        self.notice_label = ctk.CTkLabel(
            details_card,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=12),
            anchor="w",
        )
        self.notice_label.pack(fill="x", pady=(8, 0))
        self.save_question_button = ctk.CTkButton(
            details_card,
            text="",
            height=42,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self._show_prototype_notice,
        )
        self.save_question_button.pack(anchor="e", pady=(12, 0))

    def _build_footer(self):
        footer = ctk.CTkFrame(
            self,
            height=68,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        footer.pack(fill="x")
        footer.pack_propagate(False)
        self.save_quiz_button = ctk.CTkButton(
            footer,
            text="",
            width=150,
            height=42,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self._open_save_quiz_dialog,
        )
        self.save_quiz_button.pack(side="right", padx=28, pady=12)

    @staticmethod
    def _create_card(parent):
        card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        card.pack(fill="x", pady=(0, 14), padx=2)
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=20, pady=18)
        return inner

    def _apply_language(self):
        text = ADD_QUIZ_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        self.page_title.configure(text=text["title"])
        self.page_badge.configure(text=text["badge"])
        self.draft_title.configure(text=text["draft_title"])
        self.draft_count.configure(text=text["draft_count"])
        self.draft_empty.configure(text=text["draft_empty"])
        self.type_title.configure(text=text["type_title"])
        self.type_description.configure(text=text["type_description"])
        self.details_title.configure(text=text["details_title"])
        self.prompt_label.configure(text=text["prompt"])
        self.choices_label.configure(text=text["choices"])
        self.choices_hint.configure(text=text["choices_hint"])
        self.save_question_button.configure(text=text["save_question"])
        self.save_quiz_button.configure(text=text["save_quiz"])

        for index, entry in enumerate(self.option_entries, start=1):
            entry.configure(placeholder_text=f"{text['option']} {index}")

        if self.prompt_is_placeholder:
            self._set_prompt_placeholder(text["prompt_placeholder"])

        for language, button in self.language_buttons.items():
            active = language == self.language
            button.configure(
                fg_color=COLORS["primary"] if active else COLORS["surface_low"],
                hover_color=COLORS["primary_hover"] if active else COLORS["surface_hover"],
                text_color=COLORS["surface"] if active else COLORS["text_muted"],
                border_width=0 if active else 1,
                border_color=COLORS["border"],
            )

        for kind, (button, label_key) in self.type_buttons.items():
            active = kind == self.question_type
            button.configure(
                text=text[label_key],
                fg_color="#C8E7D7" if active else COLORS["surface_low"],
                hover_color="#C8E7D7" if active else COLORS["surface_hover"],
                text_color="#1B352B" if active else COLORS["text"],
                border_width=2 if active else 1,
                border_color=COLORS["primary"] if active else COLORS["border"],
            )

        self._update_media_row(text)

    def _set_language(self, language):
        self.language = language
        self.app._set_language(language)
        self._apply_language()

    def _set_question_type(self, question_type):
        self.question_type = question_type
        self._apply_language()

    def _update_media_row(self, text):
        if self.question_type == "text":
            self.media_row.pack_forget()
            return

        if not self.media_row.winfo_manager():
            self.media_row.pack(fill="x", before=self.prompt_input.master, pady=(0, 0))

        is_audio = self.question_type == "audio"
        self.media_label.configure(
            text=text["audio_file"] if is_audio else text["image_file"]
        )
        self.media_filename.configure(text=text["no_file"])
        self.media_button.configure(
            text=text["choose_audio"] if is_audio else text["choose_image"]
        )

    def _set_prompt_placeholder(self, placeholder):
        self.prompt_input.delete("1.0", "end")
        self.prompt_input.insert("1.0", placeholder)
        self.prompt_input.configure(text_color=COLORS["text_muted"])
        self.prompt_is_placeholder = True

    def _clear_prompt_placeholder(self, _event=None):
        if self.prompt_is_placeholder:
            self.prompt_input.delete("1.0", "end")
            self.prompt_input.configure(text_color=COLORS["text"])
            self.prompt_is_placeholder = False

    def _restore_prompt_placeholder(self, _event=None):
        if not self.prompt_input.get("1.0", "end-1c").strip():
            self._set_prompt_placeholder(
                ADD_QUIZ_TEXT[self.language]["prompt_placeholder"]
            )

    def _show_prototype_notice(self):
        self.notice_label.configure(
            text=ADD_QUIZ_TEXT[self.language]["prototype_notice"]
        )

    def _open_save_quiz_dialog(self):
        text = ADD_QUIZ_TEXT[self.language]
        dialog = ctk.CTkToplevel(self)
        dialog.title(text["save_quiz"])
        dialog.geometry("480x570")
        dialog.transient(self.app)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["background"])
        dialog.grid_columnconfigure(0, weight=1)

        card = ctk.CTkFrame(
            dialog,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        card.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card,
            text=text["save_quiz"],
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
        ).grid(row=0, column=0, padx=24, pady=(24, 18), sticky="w")

        fields = (
            ("quiz_name", "quiz_name_placeholder"),
            ("author", "author_placeholder"),
            ("tags", "tags_placeholder"),
        )
        for row, (label_key, placeholder_key) in enumerate(fields, start=1):
            ctk.CTkLabel(
                card,
                text=text[label_key],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=13, weight="bold"),
            ).grid(row=row * 2 - 1, column=0, padx=24, pady=(6, 4), sticky="w")
            ctk.CTkEntry(
                card,
                height=40,
                placeholder_text=text[placeholder_key],
                fg_color=COLORS["surface_low"],
                border_color=COLORS["border"],
            ).grid(
                row=row * 2,
                column=0,
                padx=24,
                pady=(0, 8),
                sticky="ew",
            )

        ctk.CTkLabel(
            card,
            text=text["cover"],
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=13, weight="bold"),
        ).grid(row=7, column=0, padx=24, pady=(8, 4), sticky="w")
        cover_row = ctk.CTkFrame(card, fg_color=COLORS["surface_low"])
        cover_row.grid(row=8, column=0, padx=24, pady=(0, 18), sticky="ew")
        ctk.CTkLabel(
            cover_row,
            text=text["no_file"],
            text_color=COLORS["text_muted"],
        ).pack(side="left", padx=10, pady=10)
        ctk.CTkButton(
            cover_row,
            text=text["upload"],
            width=120,
            command=self._show_prototype_notice,
        ).pack(side="right", padx=8, pady=6)

        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.grid(row=9, column=0, padx=24, pady=(4, 20), sticky="e")
        ctk.CTkButton(
            actions,
            text=text["cancel"],
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=dialog.destroy,
        ).pack(side="left", padx=(0, 8))
        ctk.CTkButton(
            actions,
            text=text["save_quiz"],
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            command=lambda: self._finish_visual_save(dialog),
        ).pack(side="left")

    def _finish_visual_save(self, dialog):
        dialog.destroy()
        self._show_prototype_notice()


class PlayQuizFrame(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.quiz_game = QuizGame()
        self.question_index = 0
        self.current_score = 0
        self.selected_answer = None
        self.answer_locked = False
        self.last_answer_correct = None
        self.quiz_finished = False
        self.new_best_saved = False
        self.save_failed = False
        self.answer_buttons = []

        self._build_header()
        self._build_question_card()
        self._build_result_card()
        self._apply_language()

    def _build_header(self):
        header = ctk.CTkFrame(
            self,
            height=76,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        header.pack(fill="x")
        header.pack_propagate(False)
        header.grid_columnconfigure(1, weight=1)

        self.back_button = ctk.CTkButton(
            header,
            width=140,
            height=38,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self.app._show_main_menu,
        )
        self.back_button.grid(row=0, column=0, padx=24, pady=18, sticky="w")

        progress = ctk.CTkFrame(header, fg_color="transparent")
        progress.grid(row=0, column=1, padx=16, pady=13, sticky="ew")
        progress.grid_columnconfigure(0, weight=1)
        self.progress_label = ctk.CTkLabel(
            progress,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.progress_label.pack(pady=(0, 5))
        self.progress_bar = ctk.CTkProgressBar(
            progress,
            height=8,
            corner_radius=4,
            fg_color="#E6E9E7",
            progress_color=COLORS["primary"],
        )
        self.progress_bar.pack(fill="x")
        self.progress_bar.set(0)

        actions = ctk.CTkFrame(header, fg_color="transparent")
        actions.grid(row=0, column=2, padx=24, pady=16, sticky="e")
        self.score_label = ctk.CTkLabel(
            actions,
            text="",
            height=30,
            corner_radius=15,
            fg_color="#C8E7D7",
            text_color="#1B352B",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.score_label.pack(side="left", padx=(0, 10))

        self.language_buttons = {}
        for language, label in (("en", "EN"), ("ko", "한국어")):
            button = ctk.CTkButton(
                actions,
                text=label,
                width=54,
                height=30,
                corner_radius=15,
                font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda selected=language: self._set_language(selected),
            )
            button.pack(side="left", padx=(0, 5))
            self.language_buttons[language] = button

    def _build_question_card(self):
        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color=COLORS["background"],
            corner_radius=0,
        )
        self.content.pack(fill="both", expand=True)

        self.question_card = ctk.CTkFrame(
            self.content,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=14,
        )
        self.question_card.pack(fill="x", padx=48, pady=28)
        card = self.question_card
        card.grid_columnconfigure(0, weight=1)

        meta = ctk.CTkFrame(card, fg_color="transparent")
        meta.pack(fill="x", padx=24, pady=(22, 16))
        self.question_badge = ctk.CTkLabel(
            meta,
            text="",
            height=28,
            corner_radius=14,
            fg_color="#FFDCC3",
            text_color="#4D2600",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.question_badge.pack(side="left")
        ctk.CTkLabel(
            meta,
            text="K-POP",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12, weight="bold"),
        ).pack(side="right")

        audio_card = ctk.CTkFrame(
            card,
            fg_color=COLORS["surface_low"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        audio_card.pack(fill="x", padx=24, pady=(0, 18))

        record = ctk.CTkFrame(
            audio_card,
            width=100,
            height=100,
            corner_radius=50,
            fg_color="#202B27",
        )
        record.pack(side="left", padx=18, pady=14)
        record.pack_propagate(False)
        groove = ctk.CTkFrame(
            record,
            width=68,
            height=68,
            corner_radius=34,
            fg_color="#34433D",
        )
        groove.place(relx=0.5, rely=0.5, anchor="center")
        center = ctk.CTkFrame(
            groove,
            width=18,
            height=18,
            corner_radius=9,
            fg_color="#C8E7D7",
        )
        center.place(relx=0.5, rely=0.5, anchor="center")

        audio_details = ctk.CTkFrame(audio_card, fg_color="transparent")
        audio_details.pack(side="left", fill="both", expand=True, padx=(0, 18), pady=14)
        self.audio_title = ctk.CTkLabel(
            audio_details,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=17, weight="bold"),
            anchor="w",
        )
        self.audio_title.pack(anchor="w")
        self.audio_description = ctk.CTkLabel(
            audio_details,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            wraplength=440,
            justify="left",
            anchor="w",
        )
        self.audio_description.pack(fill="x", anchor="w", pady=(5, 6))
        self.audio_status = ctk.CTkLabel(
            audio_details,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12),
            anchor="w",
        )
        self.audio_status.pack(anchor="w")
        self.audio_button = ctk.CTkButton(
            audio_card,
            text="",
            width=128,
            height=38,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            command=self._show_audio_notice,
        )
        self.audio_button.pack(side="right", padx=18, pady=14)

        self.question_label = ctk.CTkLabel(
            card,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
            justify="left",
            anchor="w",
            wraplength=720,
        )
        self.question_label.pack(fill="x", padx=24, pady=(0, 16))

        options = ctk.CTkFrame(card, fg_color="transparent")
        options.pack(fill="x", padx=24)
        for index in range(4):
            button = ctk.CTkButton(
                options,
                text="",
                height=46,
                corner_radius=8,
                fg_color=COLORS["surface_low"],
                hover_color=COLORS["surface_hover"],
                text_color=COLORS["text"],
                border_width=1,
                border_color=COLORS["border"],
                font=ctk.CTkFont(size=14),
                anchor="w",
                command=lambda selected=index: self._select_answer(selected),
            )
            button.pack(fill="x", pady=5)
            self.answer_buttons.append(button)

        self.feedback_label = ctk.CTkLabel(
            card,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.feedback_label.pack(fill="x", padx=24, pady=(12, 8))

        self.next_button = ctk.CTkButton(
            card,
            text="",
            width=180,
            height=42,
            state="disabled",
            fg_color="#E6E9E7",
            hover_color="#E6E9E7",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self._advance_quiz,
        )
        self.next_button.pack(anchor="e", padx=24, pady=(10, 22))

    def _build_result_card(self):
        self.result_card = ctk.CTkFrame(
            self.content,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=14,
        )
        self.result_title = ctk.CTkLabel(
            self.result_card,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=26, weight="bold"),
        )
        self.result_title.pack(padx=28, pady=(34, 18))

        self.result_score_label = ctk.CTkLabel(
            self.result_card,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        self.result_score_label.pack(padx=28, pady=8)

        self.result_best_score_label = ctk.CTkLabel(
            self.result_card,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=15),
        )
        self.result_best_score_label.pack(padx=28, pady=8)

        self.result_status_label = ctk.CTkLabel(
            self.result_card,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=14, weight="bold"),
            wraplength=620,
        )
        self.result_status_label.pack(padx=28, pady=12)

        buttons = ctk.CTkFrame(self.result_card, fg_color="transparent")
        buttons.pack(fill="x", padx=28, pady=(12, 30))
        self.replay_button = ctk.CTkButton(
            buttons,
            text="",
            width=150,
            height=42,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            command=self._restart_quiz,
        )
        self.replay_button.pack(side="left")

        self.result_back_button = ctk.CTkButton(
            buttons,
            text="",
            width=150,
            height=42,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self.app._show_main_menu,
        )
        self.result_back_button.pack(side="right")

    def _apply_language(self):
        text = PLAY_QUIZ_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        total_questions = len(self.quiz_game.quizzes)
        if self.quiz_finished:
            self.progress_label.configure(text=text["complete"])
            self.progress_bar.set(1 if total_questions else 0)
        elif total_questions:
            self.progress_label.configure(
                text=text["progress"].format(
                    current=self.question_index + 1,
                    total=total_questions,
                )
            )
            self.progress_bar.set((self.question_index + 1) / total_questions)
        else:
            self.progress_label.configure(text=text["no_questions_progress"])
            self.progress_bar.set(0)
        self.score_label.configure(
            text=text["score"].format(score=self.current_score)
        )
        self.question_badge.configure(text=text["badge"])
        self.audio_title.configure(text=text["audio_title"])
        self.audio_description.configure(text=text["audio_description"])
        self.audio_status.configure(text=text["audio_ready"])
        self.audio_button.configure(text=text["play_audio"])
        current_quiz = self._current_quiz()
        if current_quiz is None:
            self.question_label.configure(text=text["no_questions"])
            self.feedback_label.configure(text="")
        else:
            self.question_label.configure(text=current_quiz.question)
            self.feedback_label.configure(text=self._feedback_text(text))

        for index, button in enumerate(self.answer_buttons):
            if current_quiz is not None and index < len(current_quiz.choices):
                button.configure(
                    text=f"{chr(65 + index)}.  {current_quiz.choices[index]}",
                    state="disabled" if self.answer_locked else "normal",
                )
            else:
                button.configure(text="", state="disabled")
            self._style_answer_button(button, index)

        can_advance = self.answer_locked and not self.quiz_finished
        is_last_question = (
            total_questions > 0 and self.question_index == total_questions - 1
        )
        self.next_button.configure(
            text=text["finish"] if is_last_question else text["next"],
            state="normal" if can_advance else "disabled",
            fg_color=COLORS["primary"] if can_advance else "#E6E9E7",
            hover_color=(
                COLORS["primary_hover"] if can_advance else "#E6E9E7"
            ),
            text_color=COLORS["surface"] if can_advance else COLORS["text_muted"],
        )

        self.result_title.configure(text=text["result_title"])
        self.result_score_label.configure(
            text=text["result_score"].format(
                score=self.current_score,
                total=total_questions,
            )
        )
        self.result_best_score_label.configure(
            text=text["best_score"].format(
                score=self.quiz_game.best_score,
                total=total_questions,
            )
        )
        if self.save_failed:
            result_status = text["save_failed_result"]
        elif self.new_best_saved:
            result_status = text["new_best"]
        else:
            result_status = text["no_new_best"].format(
                score=self.quiz_game.best_score
            )
        self.result_status_label.configure(text=result_status)
        self.replay_button.configure(text=text["replay"])
        self.result_back_button.configure(text=text["result_back"])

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
        self.app._set_language(language)
        self._apply_language()

    def _current_quiz(self):
        if not self.quiz_game.quizzes or self.quiz_finished:
            return None
        return self.quiz_game.quizzes[self.question_index]

    def _feedback_text(self, text):
        if not self.answer_locked:
            return text["choose_hint"]
        if self.last_answer_correct:
            return text["correct_feedback"]

        quiz = self._current_quiz()
        if quiz is not None and 1 <= quiz.answer <= len(quiz.choices):
            answer = quiz.choices[quiz.answer - 1]
            return text["incorrect_feedback"].format(answer=answer)
        return text["incorrect_feedback"].format(answer="?")

    def _style_answer_button(self, button, index):
        quiz = self._current_quiz()
        is_correct_choice = (
            quiz is not None
            and 1 <= quiz.answer <= len(quiz.choices)
            and index == quiz.answer - 1
        )
        if self.answer_locked and quiz is not None:
            if is_correct_choice:
                fg_color = "#C8E7D7"
                text_color = "#1B352B"
                border_color = COLORS["primary"]
            elif index == self.selected_answer:
                fg_color = COLORS["error_hover"]
                text_color = COLORS["error"]
                border_color = COLORS["error"]
            else:
                fg_color = COLORS["surface_low"]
                text_color = COLORS["text_muted"]
                border_color = COLORS["border"]
        else:
            fg_color = COLORS["surface_low"]
            text_color = COLORS["text"]
            border_color = COLORS["border"]

        button.configure(
            fg_color=fg_color,
            hover_color=fg_color if self.answer_locked else COLORS["surface_hover"],
            text_color=text_color,
            border_width=(
                2
                if self.answer_locked
                and (index == self.selected_answer or is_correct_choice)
                else 1
            ),
            border_color=border_color,
        )

    def _select_answer(self, selected):
        quiz = self._current_quiz()
        if self.answer_locked or quiz is None or selected >= len(quiz.choices):
            return

        self.selected_answer = selected
        self.answer_locked = True
        self.last_answer_correct = quiz.check_answer(selected + 1)
        if self.last_answer_correct:
            self.current_score += 1
        self._apply_language()

    def _show_audio_notice(self):
        self.audio_status.configure(
            text=PLAY_QUIZ_TEXT[self.language]["audio_unavailable"]
        )

    def _advance_quiz(self):
        if not self.answer_locked or self.quiz_finished:
            return
        if self.question_index + 1 < len(self.quiz_game.quizzes):
            self.question_index += 1
            self.selected_answer = None
            self.answer_locked = False
            self.last_answer_correct = None
            self._apply_language()
            return
        self._finish_quiz()

    def _finish_quiz(self):
        if self.quiz_finished or not self.quiz_game.quizzes:
            return

        self.quiz_finished = True
        if self.current_score > self.quiz_game.best_score:
            self.new_best_saved = self.quiz_game.update_best_score(
                self.current_score
            )
            self.save_failed = not self.new_best_saved
            if self.save_failed:
                text = PLAY_QUIZ_TEXT[self.language]
                messagebox.showerror(
                    text["save_failed_title"],
                    text["save_failed"],
                    parent=self,
                )

        self.question_card.pack_forget()
        self.result_card.pack(fill="x", padx=48, pady=48)
        self._apply_language()

    def _restart_quiz(self):
        self.question_index = 0
        self.current_score = 0
        self.selected_answer = None
        self.answer_locked = False
        self.last_answer_correct = None
        self.quiz_finished = False
        self.new_best_saved = False
        self.save_failed = False
        self.result_card.pack_forget()
        self.question_card.pack(fill="x", padx=48, pady=28)
        self._apply_language()


class QuizListFrame(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.quiz_game = QuizGame()
        self.detail_dialog = None
        self.selected_pack_index = None
        self.play_notice_visible = False
        self.notice_key = None
        self.notice_pack_name = None
        self.pack_title_buttons = []
        self.pack_author_labels = []

        self._build_header()
        self._build_quiz_list()
        self._apply_language()

    def _build_header(self):
        header = ctk.CTkFrame(
            self,
            height=76,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        header.pack(fill="x")
        header.pack_propagate(False)
        header.grid_columnconfigure(1, weight=1)

        self.back_button = ctk.CTkButton(
            header,
            width=140,
            height=38,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self.app._show_main_menu,
        )
        self.back_button.grid(row=0, column=0, padx=24, pady=18, sticky="w")

        self.page_title = ctk.CTkLabel(
            header,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
            anchor="w",
        )
        self.page_title.grid(row=0, column=1, padx=12, sticky="w")

        actions = ctk.CTkFrame(header, fg_color="transparent")
        actions.grid(row=0, column=2, padx=24, pady=16, sticky="e")
        self.page_badge = ctk.CTkLabel(
            actions,
            text="",
            height=30,
            corner_radius=15,
            fg_color="#C8E7D7",
            text_color="#1B352B",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.page_badge.pack(side="left", padx=(0, 10))

        self.language_buttons = {}
        for language, label in (("en", "EN"), ("ko", "한국어")):
            button = ctk.CTkButton(
                actions,
                text=label,
                width=54,
                height=30,
                corner_radius=15,
                font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda selected=language: self._set_language(selected),
            )
            button.pack(side="left", padx=(0, 5))
            self.language_buttons[language] = button

    def _build_quiz_list(self):
        content = ctk.CTkScrollableFrame(
            self,
            fg_color=COLORS["background"],
            corner_radius=0,
        )
        content.pack(fill="both", expand=True)

        section = ctk.CTkFrame(content, fg_color="transparent")
        section.pack(fill="x", padx=58, pady=30)

        self.subtitle = ctk.CTkLabel(
            section,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=14),
            anchor="w",
            justify="left",
            wraplength=740,
        )
        self.subtitle.pack(fill="x", pady=(0, 14))

        self.status_label = ctk.CTkLabel(
            section,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=13),
            anchor="w",
        )
        self.status_label.pack(fill="x", pady=(0, 8))

        self.cards_frame = ctk.CTkFrame(section, fg_color="transparent")
        self.cards_frame.pack(fill="x")
        self.empty_label = ctk.CTkLabel(
            self.cards_frame,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=15),
            anchor="center",
        )
        self._refresh_quiz_list()

    def _refresh_quiz_list(self):
        for child in self.cards_frame.winfo_children():
            if child is not self.empty_label:
                child.destroy()

        self.pack_title_buttons = []
        self.pack_author_labels = []
        if not self.quiz_game.quiz_packs:
            self.empty_label.configure(
                text=QUIZ_LIST_TEXT[self.language]["empty"]
            )
            self.empty_label.pack(fill="x", pady=40)
            return

        self.empty_label.pack_forget()
        text = QUIZ_LIST_TEXT[self.language]
        for index, pack in enumerate(self.quiz_game.quiz_packs):
            card = ctk.CTkFrame(
                self.cards_frame,
                height=112,
                fg_color=COLORS["surface"],
                border_width=1,
                border_color=COLORS["border"],
                corner_radius=10,
            )
            card.pack(fill="x", pady=6)
            card.pack_propagate(False)

            cover = ctk.CTkFrame(
                card,
                width=78,
                height=78,
                corner_radius=8,
                fg_color=pack["color"],
            )
            cover.pack(side="left", padx=16, pady=16)
            cover.pack_propagate(False)
            ctk.CTkLabel(
                cover,
                text=pack["mark"],
                text_color=pack["text_color"],
                font=ctk.CTkFont(size=12, weight="bold"),
            ).place(relx=0.5, rely=0.5, anchor="center")

            details = ctk.CTkFrame(card, fg_color="transparent")
            details.pack(side="left", fill="both", expand=True, pady=14)
            title_button = ctk.CTkButton(
                details,
                text=pack["name"][self.language],
                height=36,
                fg_color="transparent",
                hover_color=COLORS["surface_hover"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=16, weight="bold"),
                anchor="w",
                command=lambda selected=index: self._open_quiz_details(selected),
            )
            title_button.pack(fill="x", anchor="w")
            author_label = ctk.CTkLabel(
                details,
                text=f"{text['author']} {pack['author']}",
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=13),
                anchor="w",
            )
            author_label.pack(fill="x", anchor="w")
            self.pack_title_buttons.append(title_button)
            self.pack_author_labels.append(author_label)

            ctk.CTkButton(
                card,
                text="›",
                width=38,
                height=38,
                fg_color="transparent",
                hover_color=COLORS["surface_hover"],
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=25),
                command=lambda selected=index: self._open_quiz_details(selected),
            ).pack(side="right", padx=(0, 14))

    def _apply_language(self):
        text = QUIZ_LIST_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        self.page_title.configure(text=text["title"])
        self.page_badge.configure(text=text["badge"])
        self.subtitle.configure(text=text["subtitle"])

        for index, pack in enumerate(self.quiz_game.quiz_packs):
            self.pack_title_buttons[index].configure(
                text=pack["name"][self.language]
            )
            self.pack_author_labels[index].configure(
                text=f"{text['author']} {pack['author']}"
            )
        self.empty_label.configure(text=text["empty"])
        self.status_label.configure(
            text=(
                text[self.notice_key].format(
                    name=self.notice_pack_name[self.language]
                )
                if self.notice_key
                else ""
            )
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

        if self.detail_dialog is not None and self.detail_dialog.winfo_exists():
            self._apply_detail_language()

    def _set_language(self, language):
        self.language = language
        self.app._set_language(language)
        self._apply_language()

    def _open_quiz_details(self, pack_index):
        self.selected_pack_index = pack_index
        self.play_notice_visible = False
        pack = self.quiz_game.quiz_packs[pack_index]

        dialog = ctk.CTkToplevel(self)
        self.detail_dialog = dialog
        dialog.title(QUIZ_LIST_TEXT[self.language]["detail_title"])
        dialog.geometry("540x500")
        dialog.resizable(False, False)
        dialog.configure(fg_color=COLORS["background"])
        dialog.transient(self.app)
        dialog.grab_set()
        dialog.protocol("WM_DELETE_WINDOW", self._close_detail_dialog)

        content = ctk.CTkFrame(
            dialog,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        content.pack(fill="both", expand=True, padx=20, pady=20)

        summary = ctk.CTkFrame(content, fg_color="transparent")
        summary.pack(fill="x", padx=22, pady=(22, 18))
        cover = ctk.CTkFrame(
            summary,
            width=104,
            height=104,
            corner_radius=10,
            fg_color=pack["color"],
        )
        cover.pack(side="left", padx=(0, 18))
        cover.pack_propagate(False)
        ctk.CTkLabel(
            cover,
            text=pack["mark"],
            text_color=pack["text_color"],
            font=ctk.CTkFont(size=16, weight="bold"),
        ).place(relx=0.5, rely=0.5, anchor="center")

        title_details = ctk.CTkFrame(summary, fg_color="transparent")
        title_details.pack(side="left", fill="both", expand=True)
        self.detail_name = ctk.CTkLabel(
            title_details,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=18, weight="bold"),
            justify="left",
            anchor="w",
            wraplength=330,
        )
        self.detail_name.pack(fill="x", anchor="w", pady=(8, 8))

        self.detail_author = ctk.CTkLabel(
            title_details,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            anchor="w",
            justify="left",
            wraplength=330,
        )
        self.detail_author.pack(fill="x", anchor="w")

        self.detail_tags_title = ctk.CTkLabel(
            content,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="w",
        )
        self.detail_tags_title.pack(fill="x", padx=22, pady=(4, 8))
        self.detail_tags = ctk.CTkFrame(content, fg_color="transparent")
        self.detail_tags.pack(fill="x", padx=22)

        self.detail_status = ctk.CTkLabel(
            content,
            text="",
            text_color=COLORS["primary"],
            font=ctk.CTkFont(size=13),
            anchor="w",
            wraplength=450,
        )
        self.detail_status.pack(fill="x", padx=22, pady=(20, 4))

        buttons = ctk.CTkFrame(content, fg_color="transparent")
        buttons.pack(side="bottom", fill="x", padx=22, pady=20)
        self.detail_back_button = ctk.CTkButton(
            buttons,
            text="",
            width=100,
            height=40,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self._close_detail_dialog,
        )
        self.detail_back_button.pack(side="right", padx=(8, 0))
        self.detail_play_button = ctk.CTkButton(
            buttons,
            text="",
            width=140,
            height=40,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            command=self._show_play_notice,
        )
        self.detail_play_button.pack(side="right")
        self.detail_delete_button = ctk.CTkButton(
            buttons,
            text="",
            width=130,
            height=40,
            fg_color=COLORS["error"],
            hover_color=COLORS["error_hover"],
            text_color=COLORS["surface"],
            command=self._delete_selected_pack,
        )
        self.detail_delete_button.pack(side="left")

        self._apply_detail_language()

    def _apply_detail_language(self):
        if self.selected_pack_index is None:
            return
        text = QUIZ_LIST_TEXT[self.language]
        pack = self.quiz_game.quiz_packs[self.selected_pack_index]
        self.detail_dialog.title(text["detail_title"])
        self.detail_name.configure(text=pack["name"][self.language])
        self.detail_author.configure(
            text=f"{text['author']} {pack['author']}"
        )
        self.detail_tags_title.configure(text=text["tags"])
        self.detail_back_button.configure(text=text["detail_back"])
        self.detail_play_button.configure(text=text["detail_play"])
        self.detail_delete_button.configure(text=text["delete"])
        self.detail_status.configure(
            text=text["play_notice"] if self.play_notice_visible else ""
        )

        for child in self.detail_tags.winfo_children():
            child.destroy()
        for tag in pack["tags"][self.language]:
            ctk.CTkLabel(
                self.detail_tags,
                text=tag,
                height=28,
                corner_radius=14,
                fg_color="#C8E7D7",
                text_color="#1B352B",
                font=ctk.CTkFont(size=12),
            ).pack(side="left", padx=(0, 8), pady=4)

    def _show_play_notice(self):
        self.play_notice_visible = True
        self.detail_status.configure(
            text=QUIZ_LIST_TEXT[self.language]["play_notice"]
        )

    def _delete_selected_pack(self):
        if self.selected_pack_index is None:
            return

        text = QUIZ_LIST_TEXT[self.language]
        pack = self.quiz_game.quiz_packs[self.selected_pack_index]
        name = pack["name"][self.language]
        confirmed = messagebox.askyesno(
            text["delete_title"],
            text["delete_confirm"].format(name=name),
            parent=self.detail_dialog,
        )
        if not confirmed:
            return

        if not self.quiz_game.delete_quiz_pack(self.selected_pack_index):
            messagebox.showerror(
                text["delete_title"],
                text["delete_failure"],
                parent=self.detail_dialog,
            )
            return

        self._close_detail_dialog()
        self.notice_key = "delete_success"
        self.notice_pack_name = pack["name"]
        self._refresh_quiz_list()
        self._apply_language()

    def _close_detail_dialog(self):
        if self.detail_dialog is not None:
            self.detail_dialog.destroy()
            self.detail_dialog = None
            self.selected_pack_index = None
            self.play_notice_visible = False


class CheckScoreFrame(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.podium_people = {}
        self.podium_score_labels = {}
        self.other_score_labels = {}

        self._build_header()
        self._build_scoreboard()
        self._apply_language()

    def _build_header(self):
        header = ctk.CTkFrame(
            self,
            height=76,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["surface"],
        )
        header.pack(fill="x")
        header.pack_propagate(False)
        header.grid_columnconfigure(1, weight=1)

        self.back_button = ctk.CTkButton(
            header,
            width=140,
            height=38,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self.app._show_main_menu,
        )
        self.back_button.grid(row=0, column=0, padx=24, pady=18, sticky="w")

        self.page_title = ctk.CTkLabel(
            header,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=22, weight="bold"),
            anchor="w",
        )
        self.page_title.grid(row=0, column=1, padx=12, sticky="w")

        actions = ctk.CTkFrame(header, fg_color="transparent")
        actions.grid(row=0, column=2, padx=24, pady=16, sticky="e")
        self.page_badge = ctk.CTkLabel(
            actions,
            text="",
            height=30,
            corner_radius=15,
            fg_color="#F9D8C1",
            text_color="#5D341D",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.page_badge.pack(side="left", padx=(0, 10))

        self.language_buttons = {}
        for language, label in (("en", "EN"), ("ko", "한국어")):
            button = ctk.CTkButton(
                actions,
                text=label,
                width=54,
                height=30,
                corner_radius=15,
                font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda selected=language: self._set_language(selected),
            )
            button.pack(side="left", padx=(0, 5))
            self.language_buttons[language] = button

    def _build_scoreboard(self):
        content = ctk.CTkScrollableFrame(
            self,
            fg_color=COLORS["background"],
            corner_radius=0,
        )
        content.pack(fill="both", expand=True)

        section = ctk.CTkFrame(content, fg_color="transparent")
        section.pack(fill="x", padx=72, pady=26)

        self.top_ranks_title = ctk.CTkLabel(
            section,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=20, weight="bold"),
        )
        self.top_ranks_title.pack(pady=(0, 16))

        podium = ctk.CTkFrame(section, fg_color="transparent")
        podium.pack(fill="x")
        for column in range(3):
            podium.grid_columnconfigure(column, weight=1)

        podium_layout = (
            (2, 0, 178),
            (1, 1, 218),
            (3, 2, 160),
        )
        self.podium_name_labels = {}
        for rank, column, height in podium_layout:
            person = SAMPLE_RANKS[rank - 1]
            self.podium_people[rank] = person
            is_first = rank == 1
            card = ctk.CTkFrame(
                podium,
                height=height,
                fg_color="#DCEFE5" if is_first else COLORS["surface"],
                border_width=2 if is_first else 1,
                border_color=COLORS["primary"] if is_first else COLORS["border"],
                corner_radius=12,
            )
            card.grid(
                row=0,
                column=column,
                sticky="swe",
                padx=8,
                pady=(0, 2),
            )
            card.grid_propagate(False)

            if is_first:
                ctk.CTkLabel(
                    card,
                    text="★",
                    text_color=COLORS["primary"],
                    font=ctk.CTkFont(size=28, weight="bold"),
                ).pack(pady=(12, 0))

            rank_badge = ctk.CTkLabel(
                card,
                text=f"#{rank}",
                width=58,
                height=28,
                corner_radius=14,
                fg_color=COLORS["primary"] if is_first else COLORS["surface_low"],
                text_color=COLORS["surface"] if is_first else COLORS["text_muted"],
                font=ctk.CTkFont(size=12, weight="bold"),
            )
            rank_badge.pack(pady=(12, 8) if not is_first else (2, 8))

            name_label = ctk.CTkLabel(
                card,
                text=person["name"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(
                    size=20 if is_first else 17,
                    weight="bold",
                ),
            )
            name_label.pack(pady=(0, 6))
            self.podium_name_labels[rank] = name_label

            score_label = ctk.CTkLabel(
                card,
                text="",
                text_color=COLORS["primary"],
                font=ctk.CTkFont(
                    size=18 if is_first else 16,
                    weight="bold",
                ),
            )
            score_label.pack(pady=(0, 12))
            self.podium_score_labels[rank] = score_label

        self.other_ranks_title = ctk.CTkLabel(
            section,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=17, weight="bold"),
            anchor="w",
        )
        self.other_ranks_title.pack(fill="x", pady=(24, 10))

        other_ranks = ctk.CTkFrame(
            section,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        other_ranks.pack(fill="x")
        self.other_name_labels = {}
        for rank, person in enumerate(SAMPLE_RANKS[3:], start=4):
            row = ctk.CTkFrame(other_ranks, fg_color="transparent")
            row.pack(fill="x", padx=18, pady=10)

            ctk.CTkLabel(
                row,
                text=f"#{rank}",
                width=44,
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=13, weight="bold"),
                anchor="w",
            ).pack(side="left")
            name_label = ctk.CTkLabel(
                row,
                text=person["name"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=14),
                anchor="w",
            )
            name_label.pack(side="left", fill="x", expand=True)
            self.other_name_labels[rank] = name_label

            score_label = ctk.CTkLabel(
                row,
                text="",
                text_color=COLORS["primary"],
                font=ctk.CTkFont(size=13, weight="bold"),
            )
            score_label.pack(side="right")
            self.other_score_labels[rank] = score_label

            if rank < 6:
                ctk.CTkFrame(
                    other_ranks,
                    height=1,
                    fg_color=COLORS["border"],
                ).pack(fill="x", padx=16)

        self.sample_note = ctk.CTkLabel(
            section,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12),
            wraplength=700,
            justify="center",
        )
        self.sample_note.pack(fill="x", pady=(16, 0))

    def _apply_language(self):
        text = SCOREBOARD_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        self.page_title.configure(text=text["title"])
        self.page_badge.configure(text=text["badge"])
        self.top_ranks_title.configure(text=text["top"])
        self.other_ranks_title.configure(text=text["other"])
        self.sample_note.configure(text=text["sample_note"])

        for rank, person in self.podium_people.items():
            self.podium_score_labels[rank].configure(
                text=f"{person['score']} {text['unit']}"
            )
        for rank, person in enumerate(SAMPLE_RANKS[3:], start=4):
            self.other_score_labels[rank].configure(
                text=f"{person['score']} {text['unit']}"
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
        self.app._set_language(language)
        self._apply_language()


if __name__ == "__main__":
    SoriQuizApp().mainloop()
