import customtkinter as ctk

# Globalne ustawienia motywu
ctk.set_appearance_mode("dark")  # Opcje: "System", "Dark", "Light"
ctk.set_default_color_theme("blue") # Akcenty: "blue", "green", "dark-blue"

app = ctk.CTk()
app.title("Professional Settings Manager")
app.geometry("300x500")

def zmiana(wybor):
    ctk.set_appearance_mode(wybor)

header = ctk.CTkFrame(app)
header.pack(side="top", fill="both", expand="yes")

motyw = ctk.CTkLabel(header, text="Wybierz motyw")
motyw.pack()
option = ctk.CTkOptionMenu(header, values=["Light", "Dark"], command=zmiana)
option.pack(pady=20)

btn = ctk.CTkButton(app, text="Kliknij mnie")
btn.pack(pady=20)

entry = ctk.CTkEntry(app)
entry.pack(pady=20)

checkbox = ctk.CTkCheckBox(app)
checkbox.pack(pady=20)

textbox = ctk.CTkTextbox(app)
textbox.insert(0.0, "akakasdksadsakdsakdaskasksdksadk")
textbox.pack(pady=20)
app.mainloop()