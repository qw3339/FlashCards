
import customtkinter as ctk

# Основная тема
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Цветовая палитра
COLORS = {
    "background": "#F4F7FC",
    "surface": "#FFFFFF",
    "primary": "#6386D9",
    "primary_hover": "#4D70C5",
    "light_blue": "#E8EEFC",
    "text": "#263653",
    "secondary": "#8290A8",
    "success": "#55AD8A",
    "danger": "#D8757D",
    "border": "#E4EAF4"
}

# Основные размеры и шрифты
FONT = {
    "title": ("Arial", 26, "bold"),
    "heading": ("Arial", 20, "bold"),
    "normal": ("Arial", 14),
    "small": ("Arial", 12)
}

WINDOW = {
    "width": 1000,
    "height": 700
}
