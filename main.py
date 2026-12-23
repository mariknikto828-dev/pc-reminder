import threading
import time
import customtkinter as ctk
from winotify import Notification, audio

# Настройка внешнего вида (тёмная тема)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Напоминалка для ПК")
app.geometry("400x320")
app.resizable(False, False)

# Заголовок
title_label = ctk.CTkLabel(
    app, text="Новое напоминание", font=ctk.CTkFont(size=20, weight="bold")
)
title_label.pack(pady=(20, 10))

# Поле для текста напоминания
text_entry = ctk.CTkEntry(
    app, placeholder_text="Например: попить воды", width=300, height=35
)
text_entry.pack(pady=10)

# Поле для минут
time_entry = ctk.CTkEntry(
    app, placeholder_text="Через сколько минут (например: 15)", width=300, height=35
)
time_entry.pack(pady=10)

# Статус (чтобы видеть, запустился ли таймер)
status_label = ctk.CTkLabel(app, text="", text_color="lightgreen")
status_label.pack(pady=5)


def send_reminder(message, minutes):
    time.sleep(minutes * 60)
    toast = Notification(
        app_id="Напоминалка для ПК",
        title="Напоминание!",
        msg=message,
        duration="long"
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()


def start_timer():
    message = text_entry.get().strip()
    minutes_text = time_entry.get().strip()

    if not message:
        status_label.configure(text="Напиши текст напоминания!", text_color="#ff6b6b")
        return

    try:
        minutes = float(minutes_text)
        if minutes <= 0:
            raise ValueError
    except ValueError:
        status_label.configure(text="Введи нормальное число минут!", text_color="#ff6b6b")
        return

    # Запускаем таймер в отдельном потоке, чтобы окно не зависало
    threading.Thread(target=send_reminder, args=(message, minutes), daemon=True).start()

    status_label.configure(
        text=f"Таймер запущен: «{message}» через {minutes} мин.",
        text_color="lightgreen"
    )
    text_entry.delete(0, "end")
    time_entry.delete(0, "end")


# Кнопка запуска
start_button = ctk.CTkButton(
    app, text="Запустить напоминание", width=220, height=40, command=start_timer
)
start_button.pack(pady=15)

app.mainloop()