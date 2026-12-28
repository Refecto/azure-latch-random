import random
import tkinter as tk
from tkinter import scrolledtext, messagebox

def random_styles():
    style = [
            "NEL isagi", "isagi", "gagamaru", "shidou", "nagi",
            "bachira", "chigiri", "kurona", "sae", "barou",
            "Aiku", "Aiku mastery", "yukimiya", "kunigami", "kiyora",
            "Otoya", "karasu", "kaiser", "rin",
            "Don Lorenzo", "Don Lorenzo mastery", "reo", "hiori"
        ]

    rs = random.sample(style, 1)

    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, rs)

    


def main_azure_game():

    raw = entry.get().strip(" ")
    if not raw:
        messagebox.showwarning("Error", "Input names use space")
        return
    
    names = raw.split()
    
    role = ["cf", "cm", "lw", "rw", "gk"]

    style = [
        "NEL isagi", "isagi", "gagamaru", "shidou", "nagi",
        "bachira", "chigiri", "kurona", "sae", "barou",
        "Aiku", "Aiku mastery", "yukimiya", "kunigami", "kiyora",
        "Otoya", "karasu", "kaiser", "rin",
        "Don Lorenzo", "Don Lorenzo mastery", "reo", "hiori"
    ]
    
    random.shuffle(names)
    team1_names = names[:5]
    team2_names = names[5:]
    
    # Роли и стили
    roles_team1 = random.sample(role, 5)
    roles_team2 = random.sample(role, 5)
    all_styles = random.sample(style, 10)
    styles_team1 = all_styles[:5]
    styles_team2 = all_styles[5:]
    random.shuffle(styles_team1)
    random.shuffle(styles_team2)
    
    team1 = list(zip(team1_names, roles_team1, styles_team1))
    team2 = list(zip(team2_names, roles_team2, styles_team2))
    
    output = "=" * 40 + "\n"
    output += "Команда 1:\n"
    for name, r, s in team1:
        output += f"{name} - {r} - {s}\n"
    output += "\nКоманда 2:\n"
    for name, r, s in team2:
        output += f"{name} - {r} - {s}\n"
    output += "=" * 40
    
    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, output)


root = tk.Tk()
root.title("Azure Latch Random")
root.geometry("600x500")

label = tk.Label(root, text="Welcome to Random Azure Latch", font=("Arial", 16))
label.pack(pady=10)

label_input = tk.Label(root, text="Input 10 names use space", font=("Arial", 10))
label_input.pack(pady=5)

entry = tk.Entry(root, width=50, font=("Arial", 12))
entry.pack(pady=5)


btn = tk.Button(root, text="Generate command", command=main_azure_game, bg="lightblue", font=("Arial", 12))
btn.pack(pady=10)

rs = tk.Button(root, text="random style", command=random_styles, bg="red")
rs.pack(pady=10)


text_output = scrolledtext.ScrolledText(root, width=70, height=15, font=("Courier", 10))
text_output.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

root.mainloop()

