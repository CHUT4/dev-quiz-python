import tkinter as tk
import tkinter.filedialog as filedialog
import tkinter.messagebox as messagebox
from pathlib import Path

import customtkinter as ctk
import pygame
from PIL import Image, ImageDraw, ImageOps

from quiz import QuizGame, QuizMediaCleanupError


def _create_ctk_image(path, size):
    with Image.open(path) as source:
        image = ImageOps.contain(source.convert("RGB"), size)
    return ctk.CTkImage(
        light_image=image,
        dark_image=image,
        size=size,
    )


def _create_responsive_ctk_image(path, max_size):
    with Image.open(path) as source:
        image = source.convert("RGB")
        image.thumbnail(max_size)
    image_size = image.size
    return (
        ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=image_size,
        ),
        image_size,
    )


def _play_audio_file(path):
    if pygame.mixer.get_init() is None:
        pygame.mixer.init()
    pygame.mixer.music.load(str(path))
    pygame.mixer.music.play()


def _stop_audio_file():
    if pygame.mixer.get_init() is not None:
        pygame.mixer.music.stop()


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
        "selected": '"{label}" selected.',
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
        "selected": '"{label}" 메뉴가 선택되었습니다.',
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
        "draft_count": "{count} Questions",
        "draft_count_one": "{count} Question",
        "draft_empty": "No questions saved yet. Add a question below.",
        "remove_question": "Remove",
        "question_saved": "Question added to the draft list.",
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
        "validation_title": "Check Quiz Details",
        "question_required": "Enter a question first.",
        "choices_required": "Fill in all four answer choices.",
        "media_required": "Choose a media file for this question type.",
        "pack_required": "Add at least one question before saving the quiz.",
        "name_required": "Enter a name for this quiz.",
        "author_required": "Enter the quiz author.",
        "save_error_title": "Could Not Save Quiz",
        "save_error": "The quiz could not be saved to state.json.",
        "media_error_title": "Media Error",
        "media_error": "Could not open or play this media file: {error}",
        "audio_preview": "Preview Audio",
        "quiz_name": "Quiz Name",
        "quiz_name_placeholder": "e.g. 3rd Gen K-Pop Special",
        "author": "Author",
        "author_placeholder": "e.g. Minji / @seoulbeats",
        "tags": "Quiz Tags",
        "tags_placeholder": "e.g. K-Pop, Gen 3, Guess Song",
        "cover": "Quiz Image",
        "upload": "Upload Image",
        "cancel": "Back",
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "새 퀴즈 만들기",
        "badge": "퀴즈 편집기",
        "draft_title": "퀴즈 문제 목록",
        "draft_count": "{count}문제",
        "draft_count_one": "{count}문제",
        "draft_empty": "저장된 문제가 아직 없습니다. 아래에서 문제를 추가하세요.",
        "remove_question": "삭제",
        "question_saved": "문제가 임시 목록에 추가되었습니다.",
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
        "validation_title": "퀴즈 정보 확인",
        "question_required": "문제 내용을 입력하세요.",
        "choices_required": "네 가지 보기 항목을 모두 입력하세요.",
        "media_required": "문제 유형에 맞는 미디어 파일을 선택하세요.",
        "pack_required": "퀴즈를 저장하기 전에 문제를 하나 이상 추가하세요.",
        "name_required": "퀴즈 이름을 입력하세요.",
        "author_required": "퀴즈 제작자를 입력하세요.",
        "save_error_title": "퀴즈 저장 실패",
        "save_error": "state.json에 퀴즈를 저장할 수 없습니다.",
        "media_error_title": "미디어 오류",
        "media_error": "미디어 파일을 열거나 재생할 수 없습니다: {error}",
        "audio_preview": "오디오 미리 듣기",
        "quiz_name": "퀴즈 이름",
        "quiz_name_placeholder": "예: 3세대 K-Pop 특집",
        "author": "제작자",
        "author_placeholder": "예: Minji / @seoulbeats",
        "tags": "퀴즈 태그",
        "tags_placeholder": "예: K-Pop, 3세대, 노래 맞히기",
        "cover": "퀴즈 이미지",
        "upload": "이미지 업로드",
        "cancel": "뒤로",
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
        "audio_title": "Audio Question",
        "audio_description": "Play the attached audio to answer this question.",
        "audio_ready": "Audio file ready",
        "audio_unavailable": "Audio is not available for this question.",
        "audio_error_title": "Audio Playback Error",
        "audio_error": "Could not play audio: {error}",
        "image_missing": "This image could not be loaded.",
        "play_audio": "Play Audio",
        "stop_audio": "Stop Audio",
        "choose_hint": "Choose one of the four answers above.",
        "correct_feedback": "Correct!",
        "incorrect_feedback": "Incorrect. Correct answer: {answer}",
        "next": "Next Question",
        "finish": "Submit",
        "no_questions": "There are no questions available to play.",
        "submit_score_title": "Submit Quiz Score",
        "player_name": "Player Name",
        "player_name_placeholder": "Enter your name",
        "name_required": "Enter your name to save this score.",
        "cancel": "Cancel",
        "score_submitted": "Your score has been added to the scoreboard.",
        "result_title": "Quiz Complete!",
        "result_score": "Your Score: {score} / {total}",
        "best_score": "Best for this quiz: {score} / {total}",
        "new_best": "New best score saved!",
        "save_failed_title": "Score Not Saved",
        "save_failed": "Could not save your score to state.json. Check the file and try again.",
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
        "audio_title": "오디오 문제",
        "audio_description": "첨부된 오디오를 재생하고 문제에 답하세요.",
        "audio_ready": "오디오 파일 준비됨",
        "audio_unavailable": "이 문제에는 재생할 오디오가 없습니다.",
        "audio_error_title": "오디오 재생 오류",
        "audio_error": "오디오를 재생할 수 없습니다: {error}",
        "image_missing": "이미지를 불러올 수 없습니다.",
        "play_audio": "오디오 재생",
        "stop_audio": "오디오 정지",
        "choose_hint": "위의 네 가지 보기 중 하나를 선택하세요.",
        "correct_feedback": "정답입니다!",
        "incorrect_feedback": "오답입니다. 정답: {answer}",
        "next": "다음 문제",
        "finish": "제출",
        "no_questions": "플레이할 문제가 없습니다.",
        "submit_score_title": "퀴즈 점수 제출",
        "player_name": "플레이어 이름",
        "player_name_placeholder": "이름을 입력하세요",
        "name_required": "점수를 저장하려면 이름을 입력하세요.",
        "cancel": "취소",
        "score_submitted": "점수가 점수판에 저장되었습니다.",
        "result_title": "퀴즈 완료!",
        "result_score": "내 점수: {score} / {total}",
        "best_score": "이 퀴즈 최고 점수: {score} / {total}",
        "new_best": "새 최고 점수가 저장되었습니다!",
        "save_failed_title": "점수를 저장하지 못했습니다",
        "save_failed": "state.json에 점수를 저장할 수 없습니다. 파일을 확인한 후 다시 시도하세요.",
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
        "select_title": "Choose a Quiz",
        "select_badge": "Play",
        "select_subtitle": "Choose a quiz below to start playing.",
        "search_placeholder": "Search by name, author, or tag...",
        "no_results": "No quizzes match your search.",
        "no_playable_quizzes": "No playable quizzes yet. Add one in Add Quiz.",
        "play_button": "Play",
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
        "delete_media_failure": (
            "The quiz was deleted, but some associated media could not be removed."
        ),
        "empty": "There are no quiz collections yet.",
        "play_notice": "This quiz does not contain any questions yet.",
        "question_count": "{count} questions",
        "create_success": '"{name}" was added to the quiz list.',
        "missing_cover": "Quiz cover image is unavailable.",
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "퀴즈 목록",
        "badge": "컬렉션",
        "subtitle": "아래에서 퀴즈를 선택해 상세 정보를 확인하고 시작하세요.",
        "select_title": "퀴즈 선택",
        "select_badge": "플레이",
        "select_subtitle": "플레이할 퀴즈를 선택하세요.",
        "search_placeholder": "이름, 제작자 또는 태그로 검색...",
        "no_results": "검색 결과가 없습니다.",
        "no_playable_quizzes": "플레이할 퀴즈가 없습니다. 퀴즈 추가에서 만들어 주세요.",
        "play_button": "플레이",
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
        "delete_media_failure": (
            "퀴즈는 삭제되었지만 일부 미디어 파일을 삭제하지 못했습니다."
        ),
        "empty": "퀴즈 컬렉션이 없습니다.",
        "play_notice": "이 퀴즈에는 아직 문제가 없습니다.",
        "question_count": "{count}문제",
        "create_success": '"{name}" 퀴즈가 목록에 추가되었습니다.',
        "missing_cover": "퀴즈 커버 이미지를 불러올 수 없습니다.",
    },
}

SCOREBOARD_TEXT = {
    "en": {
        "back": "Main Menu",
        "title": "Scoreboard",
        "badge": "Rankings",
        "top": "Top Ranks",
        "other": "Other Ranks",
        "score_note": "Ranked by percentage of correct answers.",
        "empty_note": "No quiz scores have been submitted yet.",
        "score_format": "{score} / {total} ({percent}%)",
        "empty_value": "—",
    },
    "ko": {
        "back": "메인 메뉴",
        "title": "점수판",
        "badge": "순위",
        "top": "상위 랭킹",
        "other": "기타 순위",
        "score_note": "정답률 기준으로 순위가 표시됩니다.",
        "empty_note": "아직 제출된 퀴즈 점수가 없습니다.",
        "score_format": "{score} / {total} ({percent}%)",
        "empty_value": "—",
    },
}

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
            self._open_play_selection()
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

    def _open_play_selection(self):
        self._open_screen(QuizListFrame, play_only=True)

    def _open_play_quiz(self, quizzes=None, quiz_name=None):
        self._open_screen(
            PlayQuizFrame,
            quizzes=quizzes,
            quiz_name=quiz_name,
        )

    def _open_quiz_list(self, created_pack_name=None):
        self._open_screen(
            QuizListFrame,
            created_pack_name=created_pack_name,
        )

    def _open_check_score(self):
        self._open_screen(CheckScoreFrame)

    def _open_screen(self, screen_class, **screen_kwargs):
        if self.active_screen is not None:
            self.active_screen.destroy()
        self.menu_frame.grid_remove()
        self.active_screen = screen_class(self, **screen_kwargs)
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
        self.quiz_game = QuizGame()
        self.question_type = "audio"
        self.correct_answer = tk.IntVar(master=self, value=1)
        self.prompt_is_placeholder = True
        self.draft_questions = []
        self.selected_media_path = None
        self.media_preview_image = None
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
        self.draft_list_frame = ctk.CTkFrame(
            draft_card,
            fg_color="transparent",
        )
        self.draft_list_frame.pack(fill="x", pady=(8, 0))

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
        self.media_preview_label = ctk.CTkLabel(
            self.media_row,
            text="",
            width=104,
            height=64,
        )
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
            command=self._choose_question_media,
        )
        self.media_button.pack(side="right", padx=12, pady=10)
        self.media_preview_button = ctk.CTkButton(
            self.media_row,
            text="",
            width=120,
            height=34,
            fg_color=COLORS["surface"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=self._preview_selected_audio,
        )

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
            command=self._save_question,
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
        self._refresh_draft_list()

    def _set_language(self, language):
        self.language = language
        self.app._set_language(language)
        self._apply_language()

    def _set_question_type(self, question_type):
        if self.question_type != question_type:
            _stop_audio_file()
            self.selected_media_path = None
            self.media_preview_image = None
        self.question_type = question_type
        self._apply_language()

    def _update_media_row(self, text):
        self.media_preview_button.pack_forget()
        self.media_preview_label.pack_forget()
        if self.question_type == "text":
            self.media_row.pack_forget()
            return

        if not self.media_row.winfo_manager():
            self.media_row.pack(fill="x", before=self.prompt_input.master, pady=(0, 0))

        is_audio = self.question_type == "audio"
        self.media_label.configure(
            text=text["audio_file"] if is_audio else text["image_file"]
        )
        self.media_filename.configure(
            text=(
                Path(self.selected_media_path).name
                if self.selected_media_path
                else text["no_file"]
            )
        )
        self.media_button.configure(
            text=text["choose_audio"] if is_audio else text["choose_image"]
        )
        if is_audio and self.selected_media_path:
            self.media_preview_button.configure(text=text["audio_preview"])
            self.media_preview_button.pack(
                side="right",
                before=self.media_button,
                padx=(0, 0),
                pady=10,
            )
        elif self.media_preview_image is not None:
            self.media_preview_label.configure(
                image=self.media_preview_image,
                text="",
            )
            self.media_preview_label.pack(
                side="right",
                before=self.media_button,
                padx=(0, 8),
                pady=4,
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

    def _choose_question_media(self):
        if self.question_type == "audio":
            file_types = (
                ("Audio files", "*.mp3 *.wav"),
                ("MP3 files", "*.mp3"),
                ("WAV files", "*.wav"),
            )
        elif self.question_type == "image":
            file_types = (
                ("Image files", "*.jpg *.jpeg *.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("PNG files", "*.png"),
            )
        else:
            return

        selected_path = filedialog.askopenfilename(
            parent=self,
            filetypes=file_types,
        )
        if not selected_path:
            return

        image = None
        if self.question_type == "image":
            try:
                image = _create_ctk_image(selected_path, (104, 64))
            except OSError as error:
                text = ADD_QUIZ_TEXT[self.language]
                messagebox.showerror(
                    text["media_error_title"],
                    text["media_error"].format(error=error),
                    parent=self,
                )
                return

        self.selected_media_path = selected_path
        self.media_preview_image = image
        self.notice_label.configure(text="")
        self._update_media_row(ADD_QUIZ_TEXT[self.language])

    def _preview_selected_audio(self):
        if not self.selected_media_path or self.question_type != "audio":
            return
        try:
            if pygame.mixer.get_init() and pygame.mixer.music.get_busy():
                _stop_audio_file()
            else:
                _play_audio_file(self.selected_media_path)
        except (OSError, pygame.error) as error:
            text = ADD_QUIZ_TEXT[self.language]
            messagebox.showerror(
                text["media_error_title"],
                text["media_error"].format(error=error),
                parent=self,
            )

    def _save_question(self):
        text = ADD_QUIZ_TEXT[self.language]
        question = (
            ""
            if self.prompt_is_placeholder
            else self.prompt_input.get("1.0", "end-1c").strip()
        )
        choices = [entry.get().strip() for entry in self.option_entries]
        if not question:
            messagebox.showerror(
                text["validation_title"],
                text["question_required"],
                parent=self,
            )
            return
        if not all(choices):
            messagebox.showerror(
                text["validation_title"],
                text["choices_required"],
                parent=self,
            )
            return
        if self.question_type != "text" and not self.selected_media_path:
            messagebox.showerror(
                text["validation_title"],
                text["media_required"],
                parent=self,
            )
            return

        self.draft_questions.append(
            {
                "question": question,
                "choices": choices,
                "answer": self.correct_answer.get(),
                "media_type": self.question_type,
                "media_source": self.selected_media_path,
            }
        )
        self._reset_question_form()
        self._apply_language()
        self.notice_label.configure(text=text["question_saved"])

    def _reset_question_form(self):
        self._set_prompt_placeholder(
            ADD_QUIZ_TEXT[self.language]["prompt_placeholder"]
        )
        for entry in self.option_entries:
            entry.delete(0, "end")
        self.correct_answer.set(1)
        self.selected_media_path = None
        self.media_preview_image = None
        _stop_audio_file()

    def _refresh_draft_list(self):
        text = ADD_QUIZ_TEXT[self.language]
        count = len(self.draft_questions)
        count_text = (
            text["draft_count_one"].format(count=count)
            if count == 1
            else text["draft_count"].format(count=count)
        )
        self.draft_count.configure(text=count_text)
        for child in self.draft_list_frame.winfo_children():
            child.destroy()

        if not self.draft_questions:
            self.draft_empty.pack(fill="x", pady=(10, 0))
            return

        self.draft_empty.pack_forget()
        for index, question in enumerate(self.draft_questions):
            row = ctk.CTkFrame(
                self.draft_list_frame,
                fg_color=COLORS["surface_low"],
                border_width=1,
                border_color=COLORS["border"],
                corner_radius=8,
            )
            row.pack(fill="x", pady=4)
            details = ctk.CTkFrame(row, fg_color="transparent")
            details.pack(side="left", fill="x", expand=True, padx=12, pady=8)
            question_type = question["media_type"]
            type_text = text[
                {
                    "text": "type_text",
                    "audio": "type_audio",
                    "image": "type_image",
                }[question_type]
            ]
            ctk.CTkLabel(
                details,
                text=f"{index + 1}. {type_text}",
                text_color=COLORS["primary"],
                font=ctk.CTkFont(size=11, weight="bold"),
                anchor="w",
            ).pack(anchor="w")
            ctk.CTkLabel(
                details,
                text=question["question"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=13),
                anchor="w",
                justify="left",
                wraplength=570,
            ).pack(fill="x", anchor="w", pady=(3, 0))
            ctk.CTkButton(
                row,
                text=text["remove_question"],
                width=82,
                height=32,
                fg_color=COLORS["surface"],
                hover_color=COLORS["surface_hover"],
                text_color=COLORS["error"],
                border_width=1,
                border_color=COLORS["border"],
                command=lambda selected=index: self._remove_draft_question(selected),
            ).pack(side="right", padx=10)

    def _remove_draft_question(self, index):
        question = self.draft_questions.pop(index)
        if question.get("media_type") == "audio":
            _stop_audio_file()
        self._refresh_draft_list()

    def destroy(self):
        _stop_audio_file()
        super().destroy()

    def _open_save_quiz_dialog(self):
        if not self.draft_questions:
            text = ADD_QUIZ_TEXT[self.language]
            messagebox.showerror(
                text["validation_title"],
                text["pack_required"],
                parent=self,
            )
            return

        text = ADD_QUIZ_TEXT[self.language]
        self.selected_cover_path = None
        self.cover_preview_image = None
        dialog = ctk.CTkToplevel(self)
        dialog.title(text["save_quiz"])
        dialog.geometry("480x590")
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
        self.quiz_metadata_entries = {}
        for row, (label_key, placeholder_key) in enumerate(fields, start=1):
            ctk.CTkLabel(
                card,
                text=text[label_key],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=13, weight="bold"),
            ).grid(row=row * 2 - 1, column=0, padx=24, pady=(6, 4), sticky="w")
            entry = ctk.CTkEntry(
                card,
                height=40,
                placeholder_text=text[placeholder_key],
                fg_color=COLORS["surface"],
                border_color=COLORS["border"],
                text_color=COLORS["text"],
                placeholder_text_color=COLORS["text_muted"],
            )
            entry.grid(
                row=row * 2,
                column=0,
                padx=24,
                pady=(0, 8),
                sticky="ew",
            )
            self.quiz_metadata_entries[label_key] = entry

        ctk.CTkLabel(
            card,
            text=text["cover"],
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=13, weight="bold"),
        ).grid(row=7, column=0, padx=24, pady=(8, 4), sticky="w")
        cover_row = ctk.CTkFrame(card, fg_color=COLORS["surface_low"])
        cover_row.grid(row=8, column=0, padx=24, pady=(0, 18), sticky="ew")
        self.cover_filename_label = ctk.CTkLabel(
            cover_row,
            text=text["no_file"],
            text_color=COLORS["text_muted"],
            anchor="w",
        )
        self.cover_filename_label.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        ctk.CTkButton(
            cover_row,
            text=text["upload"],
            width=120,
            command=self._choose_cover_image,
        ).pack(side="right", padx=8, pady=6)
        self.cover_preview_label = ctk.CTkLabel(cover_row, text="")
        self.cover_preview_label.pack(side="right", padx=8, pady=6)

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
            command=lambda: self._save_quiz_pack(dialog),
        ).pack(side="left")

    def _choose_cover_image(self):
        dialog = self.cover_filename_label.winfo_toplevel()
        selected_path = filedialog.askopenfilename(
            parent=dialog,
            filetypes=(
                ("Image files", "*.jpg *.jpeg *.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("PNG files", "*.png"),
            ),
        )
        if not selected_path:
            return
        try:
            self.cover_preview_image = _create_ctk_image(
                selected_path,
                (72, 48),
            )
        except OSError as error:
            text = ADD_QUIZ_TEXT[self.language]
            messagebox.showerror(
                text["media_error_title"],
                text["media_error"].format(error=error),
                parent=dialog,
            )
            return

        self.selected_cover_path = selected_path
        self.cover_filename_label.configure(text=Path(selected_path).name)
        self.cover_preview_label.configure(
            image=self.cover_preview_image,
            text="",
        )

    def _save_quiz_pack(self, dialog):
        text = ADD_QUIZ_TEXT[self.language]
        name = self.quiz_metadata_entries["quiz_name"].get().strip()
        author = self.quiz_metadata_entries["author"].get().strip()
        tags = [
            tag.strip()
            for tag in self.quiz_metadata_entries["tags"].get().split(",")
            if tag.strip()
        ]
        if not name:
            messagebox.showerror(
                text["validation_title"],
                text["name_required"],
                parent=dialog,
            )
            return
        if not author:
            messagebox.showerror(
                text["validation_title"],
                text["author_required"],
                parent=dialog,
            )
            return

        try:
            saved = self.quiz_game.create_quiz_pack(
                name,
                author,
                tags,
                self.draft_questions,
                self.selected_cover_path,
            )
        except (OSError, ValueError) as error:
            messagebox.showerror(
                text["save_error_title"],
                f"{text['save_error']}\n{error}",
                parent=dialog,
            )
            return
        if not saved:
            messagebox.showerror(
                text["save_error_title"],
                text["save_error"],
                parent=dialog,
            )
            return

        _stop_audio_file()
        dialog.destroy()
        self.app._open_quiz_list(
            created_pack_name={"en": name, "ko": name}
        )


class PlayQuizFrame(ctk.CTkFrame):
    def __init__(self, app, quizzes=None, quiz_name=None):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.quiz_game = QuizGame()
        self.quizzes = (
            self.quiz_game.quizzes if quizzes is None else list(quizzes)
        )
        self.quiz_name = quiz_name
        self.question_index = 0
        self.current_score = 0
        self.selected_answer = None
        self.answer_locked = False
        self.last_answer_correct = None
        self.quiz_finished = False
        self.new_best_saved = False
        self.player_name = None
        self.submission_dialog = None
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

        self.media_card = ctk.CTkFrame(
            card,
            fg_color=COLORS["surface_low"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        self.media_card.pack(fill="x", padx=24, pady=(0, 18))

        self.record_visual = ctk.CTkFrame(
            self.media_card,
            width=100,
            height=100,
            corner_radius=50,
            fg_color="#202B27",
        )
        self.record_visual.pack(side="left", padx=18, pady=14)
        self.record_visual.pack_propagate(False)
        groove = ctk.CTkFrame(
            self.record_visual,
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

        self.audio_details = ctk.CTkFrame(
            self.media_card,
            fg_color="transparent",
        )
        self.audio_details.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 18),
            pady=14,
        )
        self.audio_title = ctk.CTkLabel(
            self.audio_details,
            text="",
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=17, weight="bold"),
            anchor="w",
        )
        self.audio_title.pack(anchor="w")
        self.audio_description = ctk.CTkLabel(
            self.audio_details,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=13),
            wraplength=440,
            justify="left",
            anchor="w",
        )
        self.audio_description.pack(fill="x", anchor="w", pady=(5, 6))
        self.audio_status = ctk.CTkLabel(
            self.audio_details,
            text="",
            text_color=COLORS["text_muted"],
            font=ctk.CTkFont(size=12),
            anchor="w",
        )
        self.audio_status.pack(anchor="w")
        self.image_preview_label = ctk.CTkLabel(self.media_card, text="")
        self.audio_button = ctk.CTkButton(
            self.media_card,
            text="",
            width=128,
            height=38,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            command=self._toggle_question_audio,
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
        total_questions = len(self.quizzes)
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
        self.question_badge.configure(
            text=self._current_quiz_name(language=self.language)
        )
        current_quiz = self._current_quiz()
        if current_quiz is None:
            self.question_label.configure(text=text["no_questions"])
            self.feedback_label.configure(text="")
        else:
            self.question_label.configure(text=current_quiz.question)
            self.feedback_label.configure(text=self._feedback_text(text))
        self._apply_question_media(current_quiz, text)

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
                score=self._best_score_for_quiz(),
                total=total_questions,
            )
        )
        if self.new_best_saved:
            result_status = text["new_best"]
        else:
            result_status = text["score_submitted"]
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
        if not self.quizzes or self.quiz_finished:
            return None
        return self.quizzes[self.question_index]

    def _current_quiz_name(self, language=None):
        language = language or self.language
        if isinstance(self.quiz_name, dict):
            return self.quiz_name.get(language) or self.quiz_name.get("en")
        return self.quiz_name or PLAY_QUIZ_TEXT[language]["badge"]

    def _quiz_record_name(self):
        if isinstance(self.quiz_name, dict):
            return self.quiz_name.get("en") or self.quiz_name.get(self.language)
        return self.quiz_name or PLAY_QUIZ_TEXT["en"]["badge"]

    def _best_score_for_quiz(self):
        quiz_name = self._quiz_record_name()
        matching_scores = [
            record["score"]
            for record in self.quiz_game.score_records
            if record["quiz_name"] == quiz_name
            and record["total"] == len(self.quizzes)
        ]
        return max(matching_scores, default=0)

    def _apply_question_media(self, quiz, text):
        if quiz is None or quiz.media_type == "text":
            _stop_audio_file()
            self.media_card.pack_forget()
            return

        if not self.media_card.winfo_manager():
            self.media_card.pack(
                fill="x",
                before=self.question_label,
                padx=24,
                pady=(0, 18),
            )

        if quiz.media_type == "audio":
            self.media_card.pack_configure(fill="x", anchor="w")
            self.image_preview_label.pack_forget()
            if not self.record_visual.winfo_manager():
                self.record_visual.pack(side="left", padx=18, pady=14)
            if not self.audio_details.winfo_manager():
                self.audio_details.pack(
                    side="left",
                    fill="both",
                    expand=True,
                    padx=(0, 18),
                    pady=14,
                )
            if not self.audio_button.winfo_manager():
                self.audio_button.pack(side="right", padx=18, pady=14)
            self.audio_title.configure(text=text["audio_title"])
            self.audio_description.configure(text=text["audio_description"])
            self.audio_status.configure(
                text=Path(quiz.media_path).name
                if quiz.media_path
                else text["audio_ready"]
            )
            is_playing = (
                pygame.mixer.get_init() is not None
                and pygame.mixer.music.get_busy()
            )
            self.audio_button.configure(
                text=text["stop_audio"] if is_playing else text["play_audio"]
            )
            return

        _stop_audio_file()
        self.media_card.pack_configure(fill="none", anchor="center")
        self.record_visual.pack_forget()
        self.audio_details.pack_forget()
        self.audio_button.pack_forget()
        if not self.image_preview_label.winfo_manager():
            self.image_preview_label.pack(
                fill="none",
                expand=False,
                padx=18,
                pady=14,
            )
        else:
            self.image_preview_label.pack_configure(
                fill="none",
                expand=False,
            )
        self.media_preview_image = None
        if quiz.media_path:
            try:
                image_path = self.quiz_game.resolve_media_path(quiz.media_path)
                max_width = max(
                    320,
                    min(900, self.app.winfo_width() - 180),
                )
                self.media_preview_image, image_size = _create_responsive_ctk_image(
                    image_path,
                    (max_width, 480),
                )
                self.image_preview_label.configure(
                    image=self.media_preview_image,
                    text="",
                    width=image_size[0],
                    height=image_size[1],
                )
                return
            except (OSError, ValueError):
                pass
        self.image_preview_label.configure(
            image=None,
            text=text["image_missing"],
            text_color=COLORS["error"],
            width=420,
            height=90,
        )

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

    def _toggle_question_audio(self):
        quiz = self._current_quiz()
        if quiz is None or quiz.media_type != "audio" or not quiz.media_path:
            return
        try:
            if pygame.mixer.get_init() and pygame.mixer.music.get_busy():
                _stop_audio_file()
            else:
                _play_audio_file(
                    self.quiz_game.resolve_media_path(quiz.media_path)
                )
        except (OSError, ValueError, pygame.error) as error:
            text = PLAY_QUIZ_TEXT[self.language]
            messagebox.showerror(
                text["audio_error_title"],
                text["audio_error"].format(error=error),
                parent=self,
            )
            return
        self._apply_question_media(quiz, PLAY_QUIZ_TEXT[self.language])

    def _advance_quiz(self):
        if not self.answer_locked or self.quiz_finished:
            return
        _stop_audio_file()
        if self.question_index + 1 < len(self.quizzes):
            self.question_index += 1
            self.selected_answer = None
            self.answer_locked = False
            self.last_answer_correct = None
            self._apply_language()
            return
        self._finish_quiz()

    def _finish_quiz(self):
        if self.quiz_finished or not self.quizzes:
            return

        if (
            self.submission_dialog is not None
            and self.submission_dialog.winfo_exists()
        ):
            self.submission_dialog.focus_force()
            return

        _stop_audio_file()
        text = PLAY_QUIZ_TEXT[self.language]
        dialog = ctk.CTkToplevel(self)
        self.submission_dialog = dialog
        dialog.title(text["submit_score_title"])
        dialog.geometry("420x280")
        dialog.resizable(False, False)
        dialog.transient(self.app)
        dialog.grab_set()
        dialog.protocol(
            "WM_DELETE_WINDOW",
            lambda: self._close_score_submission_dialog(dialog),
        )

        card = ctk.CTkFrame(
            dialog,
            fg_color=COLORS["surface"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        card.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            card,
            text=text["submit_score_title"],
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=21, weight="bold"),
        ).pack(anchor="w", padx=22, pady=(22, 16))
        ctk.CTkLabel(
            card,
            text=text["player_name"],
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(anchor="w", padx=22, pady=(0, 6))

        name_entry = ctk.CTkEntry(
            card,
            height=40,
            placeholder_text=text["player_name_placeholder"],
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
            placeholder_text_color=COLORS["text_muted"],
        )
        name_entry.pack(fill="x", padx=22)
        name_entry.bind(
            "<Return>",
            lambda event: self._submit_score(dialog, event.widget),
        )

        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.pack(fill="x", padx=22, pady=(22, 20))
        ctk.CTkButton(
            actions,
            text=text["cancel"],
            width=110,
            fg_color=COLORS["surface_low"],
            hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"],
            command=lambda: self._close_score_submission_dialog(dialog),
        ).pack(side="right", padx=(8, 0))
        ctk.CTkButton(
            actions,
            text=text["finish"],
            width=120,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["surface"],
            command=lambda: self._submit_score(dialog, name_entry),
        ).pack(side="right")
        name_entry.focus_set()

    def _close_score_submission_dialog(self, dialog):
        if self.submission_dialog is dialog:
            self.submission_dialog = None
        dialog.destroy()

    def _submit_score(self, dialog, name_entry):
        text = PLAY_QUIZ_TEXT[self.language]
        name = name_entry.get().strip()
        if not name:
            messagebox.showerror(
                text["submit_score_title"],
                text["name_required"],
                parent=dialog,
            )
            name_entry.focus_set()
            return

        previous_best = self._best_score_for_quiz()
        try:
            saved = self.quiz_game.submit_score(
                name,
                self.current_score,
                len(self.quizzes),
                self._quiz_record_name(),
            )
        except ValueError as error:
            messagebox.showerror(
                text["save_failed_title"],
                f"{text['save_failed']}\n{error}",
                parent=dialog,
            )
            return
        if not saved:
            messagebox.showerror(
                text["save_failed_title"],
                text["save_failed"],
                parent=dialog,
            )
            return

        self.player_name = name
        self.new_best_saved = self.current_score > previous_best
        self.quiz_finished = True
        self.submission_dialog = None
        dialog.destroy()
        self.question_card.pack_forget()
        self.result_card.pack(fill="x", padx=48, pady=48)
        self._apply_language()

    def _restart_quiz(self):
        _stop_audio_file()
        self.question_index = 0
        self.current_score = 0
        self.selected_answer = None
        self.answer_locked = False
        self.last_answer_correct = None
        self.quiz_finished = False
        self.new_best_saved = False
        self.player_name = None
        self.result_card.pack_forget()
        self.question_card.pack(fill="x", padx=48, pady=28)
        self._apply_language()

    def destroy(self):
        _stop_audio_file()
        super().destroy()


class QuizListFrame(ctk.CTkFrame):
    def __init__(self, app, created_pack_name=None, play_only=False):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.quiz_game = QuizGame()
        self.play_only = play_only
        self.detail_dialog = None
        self.selected_pack_index = None
        self.notice_key = "create_success" if created_pack_name else None
        self.notice_pack_name = created_pack_name
        self.visible_packs = []
        self.pack_title_buttons = []
        self.pack_author_labels = []
        self.pack_action_buttons = []
        self.cover_images = []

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

        self.search_entry = ctk.CTkEntry(
            section,
            height=40,
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
            placeholder_text_color=COLORS["text_muted"],
        )
        self.search_entry.pack(fill="x", pady=(0, 12))
        self.search_entry.bind("<KeyRelease>", self._search_quizzes)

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

    def _matches_search(self, pack, query):
        if not query:
            return True

        values = list(pack.get("name", {}).values())
        values.append(pack.get("author", ""))
        for tags in pack.get("tags", {}).values():
            values.extend(tags)
        search_content = " ".join(values).casefold()
        return query in search_content

    def _get_visible_packs(self):
        entries = [
            (index, pack)
            for index, pack in enumerate(self.quiz_game.quiz_packs)
            if not self.play_only or pack.get("questions")
        ]

        query = self.search_entry.get().strip().casefold()
        return [
            (index, pack)
            for index, pack in entries
            if self._matches_search(pack, query)
        ]

    def _search_quizzes(self, event):
        if event.widget is self.search_entry:
            self._refresh_quiz_list()

    def _refresh_quiz_list(self):
        for child in self.cards_frame.winfo_children():
            if child is not self.empty_label:
                child.destroy()

        self.visible_packs = self._get_visible_packs()
        self.pack_title_buttons = []
        self.pack_author_labels = []
        self.pack_action_buttons = []
        self.cover_images = []
        text = QUIZ_LIST_TEXT[self.language]
        if not self.visible_packs:
            if self.search_entry.get().strip():
                empty_text = text["no_results"]
            elif self.play_only:
                empty_text = text["no_playable_quizzes"]
            else:
                empty_text = text["empty"]
            self.empty_label.configure(text=empty_text)
            self.empty_label.pack(fill="x", pady=40)
            return

        self.empty_label.pack_forget()
        for pack_index, pack in self.visible_packs:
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

            cover, cover_image = self._create_pack_cover(
                card,
                pack,
                (78, 78),
                12,
            )
            cover.pack(side="left", padx=16, pady=16)
            if cover_image is not None:
                self.cover_images.append(cover_image)

            details = ctk.CTkFrame(card, fg_color="transparent")
            details.pack(side="left", fill="both", expand=True, pady=14)
            if self.play_only:
                command = lambda selected=pack_index: self._play_quiz_pack(selected)
            else:
                command = lambda selected=pack_index: self._open_quiz_details(selected)
            title_button = ctk.CTkButton(
                details,
                text=pack["name"][self.language],
                height=36,
                fg_color="transparent",
                hover_color=COLORS["surface_hover"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=16, weight="bold"),
                anchor="w",
                command=command,
            )
            title_button.pack(fill="x", anchor="w")
            author_label = ctk.CTkLabel(
                details,
                text=self._pack_summary(pack, text),
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=13),
                anchor="w",
            )
            author_label.pack(fill="x", anchor="w")
            self.pack_title_buttons.append(title_button)
            self.pack_author_labels.append(author_label)

            if self.play_only:
                action_button = ctk.CTkButton(
                    card,
                    text=text["play_button"],
                    width=110,
                    height=38,
                    fg_color=COLORS["primary"],
                    hover_color=COLORS["primary_hover"],
                    text_color=COLORS["surface"],
                    command=lambda selected=pack_index: self._play_quiz_pack(selected),
                )
                action_button.pack(side="right", padx=16)
            else:
                action_button = ctk.CTkButton(
                    card,
                    text="›",
                    width=38,
                    height=38,
                    fg_color="transparent",
                    hover_color=COLORS["surface_hover"],
                    text_color=COLORS["text_muted"],
                    font=ctk.CTkFont(size=25),
                    command=lambda selected=pack_index: self._open_quiz_details(selected),
                )
                action_button.pack(side="right", padx=(0, 14))
            self.pack_action_buttons.append(action_button)

    def _apply_language(self):
        text = QUIZ_LIST_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        self.page_title.configure(
            text=text["select_title"] if self.play_only else text["title"]
        )
        self.page_badge.configure(
            text=text["select_badge"] if self.play_only else text["badge"]
        )
        self.subtitle.configure(
            text=text["select_subtitle"] if self.play_only else text["subtitle"]
        )
        self.search_entry.configure(
            placeholder_text=text["search_placeholder"]
        )

        for index, (_, pack) in enumerate(self.visible_packs):
            self.pack_title_buttons[index].configure(
                text=pack["name"][self.language]
            )
            self.pack_author_labels[index].configure(
                text=self._pack_summary(pack, text)
            )
            if self.play_only:
                self.pack_action_buttons[index].configure(
                    text=text["play_button"]
                )
        if not self.visible_packs:
            if self.search_entry.get().strip():
                empty_text = text["no_results"]
            elif self.play_only:
                empty_text = text["no_playable_quizzes"]
            else:
                empty_text = text["empty"]
            self.empty_label.configure(text=empty_text)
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

    def _pack_summary(self, pack, text):
        question_count = len(pack.get("questions", []))
        return (
            f"{text['author']} {pack['author']} · "
            f"{text['question_count'].format(count=question_count)}"
        )

    def _create_pack_cover(self, parent, pack, size, mark_font_size):
        cover = ctk.CTkFrame(
            parent,
            width=size[0],
            height=size[1],
            corner_radius=8,
            fg_color=pack["color"],
        )
        cover.pack_propagate(False)
        cover_image = None
        missing_image = False
        if pack.get("cover_path"):
            try:
                cover_image = _create_ctk_image(
                    self.quiz_game.resolve_media_path(pack["cover_path"]),
                    size,
                )
            except (OSError, ValueError):
                missing_image = True

        if cover_image is not None:
            ctk.CTkLabel(
                cover,
                image=cover_image,
                text="",
            ).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(
                cover,
                text="!" if missing_image else pack["mark"],
                text_color=COLORS["error"] if missing_image else pack["text_color"],
                font=ctk.CTkFont(
                    size=mark_font_size,
                    weight="bold",
                ),
            ).place(relx=0.5, rely=0.5, anchor="center")
        return cover, cover_image

    def _open_quiz_details(self, pack_index):
        self.selected_pack_index = pack_index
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
        cover, cover_image = self._create_pack_cover(
            summary,
            pack,
            (104, 104),
            16,
        )
        cover.pack(side="left", padx=(0, 18))
        if cover_image is not None:
            self.detail_cover_image = cover_image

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
            command=self._play_selected_pack,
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
        question_count = len(
            self.quiz_game.get_quiz_pack_questions(self.selected_pack_index)
        )
        self.detail_status.configure(
            text=(
                text["question_count"].format(count=question_count)
                if question_count
                else text["play_notice"]
            )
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

    def _play_quiz_pack(self, pack_index):
        questions = self.quiz_game.get_quiz_pack_questions(pack_index)
        quiz_name = self.quiz_game.quiz_packs[pack_index]["name"]

        if not questions:
            self.status_label.configure(
                text=QUIZ_LIST_TEXT[self.language]["play_notice"]
            )
            return

        self.app._open_play_quiz(
            quizzes=questions,
            quiz_name=quiz_name,
        )

    def _play_selected_pack(self):
        if self.selected_pack_index is None:
            return
        questions = self.quiz_game.get_quiz_pack_questions(
            self.selected_pack_index
        )
        if not questions:
            self.detail_status.configure(
                text=QUIZ_LIST_TEXT[self.language]["play_notice"]
            )
            return
        quiz_name = self.quiz_game.quiz_packs[self.selected_pack_index]["name"]
        self._close_detail_dialog()
        self.app._open_play_quiz(
            quizzes=questions,
            quiz_name=quiz_name,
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

        media_cleanup_failed = False
        try:
            deleted = self.quiz_game.delete_quiz_pack(self.selected_pack_index)
        except QuizMediaCleanupError:
            deleted = True
            media_cleanup_failed = True

        if not deleted:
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
        if media_cleanup_failed:
            messagebox.showwarning(
                text["delete_title"],
                text["delete_media_failure"],
                parent=self,
            )

    def _close_detail_dialog(self):
        if self.detail_dialog is not None:
            self.detail_dialog.destroy()
            self.detail_dialog = None
            self.selected_pack_index = None


class CheckScoreFrame(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app, fg_color=COLORS["background"])
        self.app = app
        self.language = app.language
        self.quiz_game = QuizGame()
        self.score_records = sorted(
            self.quiz_game.score_records,
            key=lambda record: (
                record["score"] / record["total"],
                record["score"],
            ),
            reverse=True,
        )
        self.podium_people = {}
        self.podium_score_labels = {}
        self.podium_quiz_labels = {}
        self.other_score_labels = {}
        self.other_quiz_labels = {}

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
            person = (
                self.score_records[rank - 1]
                if len(self.score_records) >= rank
                else None
            )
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
                text=person["name"] if person else "",
                text_color=COLORS["text"],
                font=ctk.CTkFont(
                    size=20 if is_first else 17,
                    weight="bold",
                ),
            )
            name_label.pack(pady=(0, 6))
            self.podium_name_labels[rank] = name_label

            quiz_label = ctk.CTkLabel(
                card,
                text=person["quiz_name"] if person else "",
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=11),
                wraplength=150,
            )
            quiz_label.pack(pady=(0, 6))
            self.podium_quiz_labels[rank] = quiz_label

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
        for rank, person in enumerate(self.score_records[3:], start=4):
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
            details = ctk.CTkFrame(row, fg_color="transparent")
            details.pack(side="left", fill="x", expand=True)
            name_label = ctk.CTkLabel(
                details,
                text=person["name"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=14),
                anchor="w",
            )
            name_label.pack(anchor="w")
            self.other_name_labels[rank] = name_label

            quiz_label = ctk.CTkLabel(
                details,
                text=person["quiz_name"],
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont(size=11),
                anchor="w",
            )
            quiz_label.pack(anchor="w")
            self.other_quiz_labels[rank] = quiz_label

            score_label = ctk.CTkLabel(
                row,
                text="",
                text_color=COLORS["primary"],
                font=ctk.CTkFont(size=13, weight="bold"),
            )
            score_label.pack(side="right")
            self.other_score_labels[rank] = score_label

            if rank < len(self.score_records):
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

    @staticmethod
    def _format_score(person, text):
        if person is None:
            return text["empty_value"]
        percentage = round(100 * person["score"] / person["total"])
        return text["score_format"].format(
            score=person["score"],
            total=person["total"],
            percent=percentage,
        )

    def _apply_language(self):
        text = SCOREBOARD_TEXT[self.language]
        self.back_button.configure(text=text["back"])
        self.page_title.configure(text=text["title"])
        self.page_badge.configure(text=text["badge"])
        self.top_ranks_title.configure(text=text["top"])
        self.other_ranks_title.configure(text=text["other"])
        self.sample_note.configure(
            text=text["score_note"] if self.score_records else text["empty_note"]
        )

        for rank, person in self.podium_people.items():
            self.podium_name_labels[rank].configure(
                text=person["name"] if person else text["empty_value"]
            )
            self.podium_quiz_labels[rank].configure(
                text=person["quiz_name"] if person else ""
            )
            self.podium_score_labels[rank].configure(
                text=self._format_score(person, text)
            )
        for rank, person in enumerate(self.score_records[3:], start=4):
            self.other_name_labels[rank].configure(text=person["name"])
            self.other_quiz_labels[rank].configure(text=person["quiz_name"])
            self.other_score_labels[rank].configure(
                text=self._format_score(person, text)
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
