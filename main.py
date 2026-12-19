import customtkinter as ctk
from tkinter import messagebox

from styles import COLORS, FONT, WINDOW


class FlashCardsApp:

    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("FlashCards — изучай легко")
        self.root.geometry("1150x800")
        self.root.minsize(1150, 800)

        self.cards = []
        self.selected_index = None
        self.study_index = 0

        self.studied_count = 0
        self.known_count = 0
        self.unknown_count = 0

        self.load_cards()
        self.create_interface()
        self.update_cards_list()
        self.update_statistics()
        self.show_study_card()

    # Работа с файлами
    def load_cards(self):
        import json
        import os

        if os.path.exists("cards.json"):
            try:
                with open("cards.json", "r", encoding="utf-8") as file:
                    data = json.load(file)

                if isinstance(data, list):
                    self.cards = [
                        card for card in data
                        if isinstance(card, dict)
                        and isinstance(card.get("question"), str)
                        and isinstance(card.get("answer"), str)
                    ]

            except (json.JSONDecodeError, OSError):
                self.cards = []

    def save_cards(self):
        import json

        try:
            with open("cards.json", "w", encoding="utf-8") as file:
                json.dump(
                    self.cards,
                    file,
                    ensure_ascii=False,
                    indent=4
                )
        except OSError as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось сохранить карточки:\n{error}"
            )

    # Общие элементы интерфейса
    def create_interface(self):

        header = ctk.CTkFrame(
            self.root,
            fg_color=COLORS["surface"],
            corner_radius=0,
            height=110
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="✦ FlashCards",
            font=FONT["title"],
            text_color=COLORS["primary"]
        ).pack(pady=(18, 3))

        ctk.CTkLabel(
            header,
            text="Учи новое легко и с удовольствием",
            font=FONT["small"],
            text_color=COLORS["secondary"]
        ).pack()

        self.tabs = ctk.CTkTabview(
            self.root,
            fg_color=COLORS["surface"],
            segmented_button_fg_color="#E9EEF8",
            segmented_button_selected_color=COLORS["primary"],
            segmented_button_selected_hover_color=COLORS["primary_hover"],
            segmented_button_unselected_color="#E9EEF8",
            segmented_button_unselected_hover_color="#DCE5F5",
            text_color=COLORS["text"],
            corner_radius=15
        )

        self.tabs.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        self.tabs.add("Мои карточки")
        self.tabs.add("Обучение")
        self.tabs.add("Статистика")

        self.cards_tab = self.tabs.tab("Мои карточки")
        self.study_tab = self.tabs.tab("Обучение")
        self.stats_tab = self.tabs.tab("Статистика")

        self.create_cards_tab()
        self.create_study_tab()
        self.create_stats_tab()

    def create_title(self, parent, title, subtitle):
        ctk.CTkLabel(
            parent,
            text=title,
            font=FONT["heading"],
            text_color=COLORS["text"]
        ).pack(pady=(22, 4))

        ctk.CTkLabel(
            parent,
            text=subtitle,
            font=FONT["small"],
            text_color=COLORS["secondary"]
        ).pack(pady=(0, 15))

    def create_button(
        self, parent, text, command,
        color=None, width=145
    ):
        if color is None:
            color = COLORS["primary"]

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            width=width,
            height=40,
            corner_radius=10,
            fg_color=color,
            hover_color=COLORS["primary_hover"],
            font=FONT["normal"]
        )

    # Раздел карточек
    def create_cards_tab(self):

        self.create_title(
            self.cards_tab,
            "Мои карточки",
            "Создавай и редактируй свои учебные материалы"
        )

        form = ctk.CTkFrame(
            self.cards_tab,
            fg_color=COLORS["surface"],
            corner_radius=12
        )
        form.pack(fill="x", padx=25, pady=5)

        ctk.CTkLabel(
            form,
            text="Вопрос",
            font=FONT["normal"],
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=10)

        self.question_entry = ctk.CTkEntry(
            form,
            height=40,
            placeholder_text="Введите вопрос...",
            font=FONT["normal"],
            border_color=COLORS["border"]
        )
        self.question_entry.pack(
            fill="x", padx=10, pady=(5, 12)
        )

        ctk.CTkLabel(
            form,
            text="Ответ",
            font=FONT["normal"],
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=10)

        self.answer_entry = ctk.CTkEntry(
            form,
            height=40,
            placeholder_text="Введите ответ...",
            font=FONT["normal"],
            border_color=COLORS["border"]
        )
        self.answer_entry.pack(
            fill="x", padx=10, pady=(5, 12)
        )

        buttons = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )
        buttons.pack(pady=(0, 12))

        self.create_button(
            buttons, "＋ Добавить",
            self.add_card, COLORS["success"]
        ).pack(side="left", padx=5)

        self.create_button(
            buttons, "Изменить",
            self.edit_card
        ).pack(side="left", padx=5)

        self.create_button(
            buttons, "Удалить",
            self.delete_card, COLORS["danger"]
        ).pack(side="left", padx=5)

        ctk.CTkLabel(
            self.cards_tab,
            text="Сохранённые карточки",
            font=("Arial", 13, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=30, pady=(12, 5))

        self.cards_list = ctk.CTkScrollableFrame(
            self.cards_tab,
            fg_color=COLORS["background"],
            corner_radius=12
        )
        self.cards_list.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

    # Обновление списка карточек
    def update_cards_list(self):
        for widget in self.cards_list.winfo_children():
            widget.destroy()

        if not self.cards:
            ctk.CTkLabel(
                self.cards_list,
                text="Пока нет карточек. Добавь первую!",
                font=FONT["normal"],
                text_color=COLORS["secondary"]
            ).pack(pady=25)
            return

        for index, card in enumerate(self.cards):

            color = (
                COLORS["light_blue"]
                if index == self.selected_index
                else COLORS["surface"]
            )

            button = ctk.CTkButton(
                self.cards_list,
                text=f"{index + 1}.  {card['question']}",
                anchor="w",
                height=42,
                corner_radius=8,
                fg_color=color,
                hover_color="#DCE7FA",
                text_color=COLORS["text"],
                font=FONT["normal"],
                command=lambda i=index: self.select_card(i)
            )

            button.pack(fill="x", padx=5, pady=4)

    # Выбор карточки
    def select_card(self, index):
        self.selected_index = index

        self.question_entry.delete(0, "end")
        self.answer_entry.delete(0, "end")

        self.question_entry.insert(
            0, self.cards[index]["question"]
        )
        self.answer_entry.insert(
            0, self.cards[index]["answer"]
        )

        self.update_cards_list()

    # Добавление
    def add_card(self):
        question = self.question_entry.get().strip()
        answer = self.answer_entry.get().strip()

        if not question or not answer:
            messagebox.showwarning(
                "Внимание",
                "Заполни вопрос и ответ!"
            )
            return

        self.cards.append({
            "question": question,
            "answer": answer
        })

        self.save_cards()
        self.clear_fields()
        self.update_cards_list()
        self.update_statistics()
        self.show_study_card()

        messagebox.showinfo(
            "Готово",
            "Карточка добавлена!"
        )

    # Изменение
    def edit_card(self):
        if self.selected_index is None:
            messagebox.showwarning(
                "Внимание",
                "Сначала выбери карточку из списка!"
            )
            return

        question = self.question_entry.get().strip()
        answer = self.answer_entry.get().strip()

        if not question or not answer:
            messagebox.showwarning(
                "Внимание",
                "Заполни оба поля!"
            )
            return

        self.cards[self.selected_index] = {
            "question": question,
            "answer": answer
        }

        self.save_cards()
        self.clear_fields()
        self.update_cards_list()
        self.update_statistics()
        self.show_study_card()

        messagebox.showinfo(
            "Готово",
            "Карточка изменена!"
        )

    # Удаление
    def delete_card(self):
        if self.selected_index is None:
            messagebox.showwarning(
                "Внимание",
                "Выбери карточку для удаления!"
            )
            return

        if messagebox.askyesno(
            "Подтверждение",
            "Удалить выбранную карточку?"
        ):
            del self.cards[self.selected_index]
            self.selected_index = None

            if self.cards:
                self.study_index %= len(self.cards)
            else:
                self.study_index = 0

            self.save_cards()
            self.clear_fields()
            self.update_cards_list()
            self.update_statistics()
            self.show_study_card()

    def clear_fields(self):
        self.question_entry.delete(0, "end")
        self.answer_entry.delete(0, "end")
        self.selected_index = None
        self.update_cards_list()

    # Раздел обучения
    def create_study_tab(self):

        self.create_title(
            self.study_tab,
            "Время учиться!",
            "Проверь свои знания с помощью карточек"
        )

        self.progress_label = ctk.CTkLabel(
            self.study_tab,
            text="Карточка 0 из 0",
            font=FONT["normal"],
            text_color=COLORS["secondary"]
        )
        self.progress_label.pack(pady=(8, 3))

        self.study_stats_label = ctk.CTkLabel(
            self.study_tab,
            text="Изучено: 0    |    Знаю: 0    |    Не знаю: 0",
            font=FONT["small"],
            text_color=COLORS["secondary"]
        )
        self.study_stats_label.pack(pady=(0, 10))

        self.question_frame = ctk.CTkFrame(
            self.study_tab,
            fg_color=COLORS["light_blue"],
            corner_radius=18,
            height=190
        )
        self.question_frame.pack(
            fill="x",
            padx=60,
            pady=15
        )
        self.question_frame.pack_propagate(False)

        ctk.CTkLabel(
            self.question_frame,
            text="ВОПРОС",
            font=FONT["small"],
            text_color=COLORS["primary"]
        ).pack(pady=(25, 10))

        self.question_label = ctk.CTkLabel(
            self.question_frame,
            text="Добавь карточки для начала обучения",
            font=("Arial", 20, "bold"),
            text_color=COLORS["text"],
            wraplength=650
        )
        self.question_label.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.answer_label = ctk.CTkLabel(
            self.study_tab,
            text="Нажми кнопку, чтобы увидеть ответ",
            font=FONT["normal"],
            text_color=COLORS["success"],
            wraplength=650
        )
        self.answer_label.pack(pady=12)

        self.create_button(
            self.study_tab,
            "Показать ответ",
            self.show_answer
        ).pack(pady=8)

        buttons = ctk.CTkFrame(
            self.study_tab,
            fg_color="transparent"
        )
        buttons.pack(pady=20)

        self.create_button(
            buttons, "← Назад",
            self.previous_card,
            COLORS["secondary"]
        ).pack(side="left", padx=6)

        self.create_button(
            buttons, "Не знаю",
            self.next_card,
            COLORS["danger"]
        ).pack(side="left", padx=6)

        self.create_button(
            buttons, "✓ Знаю",
            self.mark_known,
            COLORS["success"]
        ).pack(side="left", padx=6)

    # Обновление счётчиков на вкладке обучения
    def update_study_progress(self):
        if not hasattr(self, "study_stats_label"):
            return

        self.study_stats_label.configure(
            text=(
                f"Изучено: {self.studied_count}    |    "
                f"Знаю: {self.known_count}    |    "
                f"Не знаю: {self.unknown_count}"
            )
        )

    # Показ текущей карточки
    def show_study_card(self):
        if not hasattr(self, "question_label"):
            return

        self.update_study_progress()

        if not self.cards:
            self.question_label.configure(
                text="Пока нет карточек.\\nДобавь их в разделе «Мои карточки»."
            )
            self.answer_label.configure(text="")
            self.progress_label.configure(
                text="Карточка 0 из 0"
            )
            return

        self.study_index %= len(self.cards)
        card = self.cards[self.study_index]

        self.question_label.configure(
            text=card["question"]
        )

        self.answer_label.configure(
            text="Нажми кнопку, чтобы увидеть ответ"
        )

        self.progress_label.configure(
            text=f"Карточка {self.study_index + 1} из {len(self.cards)}"
        )

    # Показ ответа
    def show_answer(self):
        if not self.cards:
            return

        answer = self.cards[self.study_index]["answer"]

        self.answer_label.configure(
            text=f"Ответ:\n{answer}"
        )

    # Следующая карточка
    def next_card(self):
        if not self.cards:
            return

        self.studied_count += 1
        self.unknown_count += 1
        self.study_index = (
            self.study_index + 1
        ) % len(self.cards)

        self.show_study_card()
        self.update_statistics()

    # Предыдущая карточка
    def previous_card(self):
        if not self.cards:
            return

        self.study_index = (
            self.study_index - 1
        ) % len(self.cards)

        self.show_study_card()

    # Ответ известен
    def mark_known(self):
        if not self.cards:
            return

        self.known_count += 1
        self.studied_count += 1

        self.study_index = (
            self.study_index + 1
        ) % len(self.cards)

        self.show_study_card()
        self.update_statistics()

    # Раздел статистики
    def create_stats_tab(self):

        self.create_title(
            self.stats_tab,
            "Мои результаты",
            "Следи за своими успехами в обучении"
        )

        self.create_stat_card(
            self.stats_tab,
            "Всего карточек",
            "total"
        )

        self.create_stat_card(
            self.stats_tab,
            "Просмотрено карточек",
            "studied"
        )

        self.create_stat_card(
            self.stats_tab,
            "Известных ответов",
            "known"
        )

        ctk.CTkLabel(
            self.stats_tab,
            text="Продолжай заниматься и улучшай свои результаты!",
            font=FONT["small"],
            text_color=COLORS["secondary"]
        ).pack(pady=20)

    # Создание блока статистики
    def create_stat_card(self, parent, title, name):

        frame = ctk.CTkFrame(
            parent,
            fg_color=COLORS["background"],
            corner_radius=14
        )
        frame.pack(
            fill="x",
            padx=55,
            pady=8
        )

        ctk.CTkLabel(
            frame,
            text=title,
            font=FONT["normal"],
            text_color=COLORS["secondary"]
        ).pack(pady=(12, 2))

        label = ctk.CTkLabel(
            frame,
            text="0",
            font=("Arial", 25, "bold"),
            text_color=COLORS["primary"]
        )
        label.pack(pady=(0, 12))

        if name == "total":
            self.total_label = label
        elif name == "studied":
            self.studied_label = label
        elif name == "known":
            self.known_label = label

    # Обновление статистики
    def update_statistics(self):
        if not hasattr(self, "total_label"):
            return

        self.total_label.configure(
            text=str(len(self.cards))
        )

        self.studied_label.configure(
            text=str(self.studied_count)
        )

        self.known_label.configure(
            text=str(self.known_count)
        )

    # Запуск
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = FlashCardsApp()
    app.run()\n