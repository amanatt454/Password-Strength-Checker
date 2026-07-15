import customtkinter as ctk
import re

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Password Strength Checker")
app.geometry("500x400")

heading = ctk.CTkLabel(
    app,
    text="Password Strength Checker",
    font=("Arial", 24, "bold")
)
heading.pack(pady=20)

password_entry = ctk.CTkEntry(
    app,
    width=250,
    show="*",
    placeholder_text="Enter Password"
)
password_entry.pack(pady=20)

result_label = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 18)
)
result_label.pack(pady=20)
def check_password():

    password = password_entry.get()

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    progress.set(score / 5)

    if score <= 2:
        result_label.configure(
            text="Weak Password",
            text_color="red"
        )

    elif score == 3 or score == 4:
        result_label.configure(
            text="Medium Password",
            text_color="orange"
        )

    else:
        result_label.configure(
            text="Strong Password",
            text_color="green"
        )
check_button = ctk.CTkButton(
    app,
    text="Check Strength",
    command=check_password
)
check_button.pack(pady=20)
progress = ctk.CTkProgressBar(app, width=250)
progress.pack(pady=10)
progress.set(0)
def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
    else:
        password_entry.configure(show="*")


show_password = ctk.CTkCheckBox(
    app,
    text="Show Password",
    command=toggle_password
)

show_password.pack()
app.mainloop()