import tkinter as tk
from tkinter import scrolledtext

# Function to extract first words
def extract_first_words():
    text = input_area.get("1.0", tk.END).strip()
    if not text:
        output_area.delete("1.0", tk.END)
        output_area.insert(tk.END, "Prosím, zadajte text.")
        return

    sentences = text.split("\n")  # each sentence per line
    first_words = []

    for sentence in sentences:
        words = sentence.strip().split()
        if words:
            first_words.append(words[0])

    output_area.delete("1.0", tk.END)
    output_area.insert(tk.END, "\n".join(first_words))

# Main window
window = tk.Tk()
window.title("Extraktor prvého slova")
window.geometry("600x500")
window.configure(bg="#e8f0fe")

# Title
title_label = tk.Label(window, text="Extrahovať prvé slovo zo zoznamu viet", font=("Arial", 16, "bold"), bg="#e8f0fe", fg="#1a3d7c")
title_label.pack(pady=10)

# Input label
input_label = tk.Label(window, text="Zadajte zoznam viet (každá veta na nový riadok):", bg="#e8f0fe", font=("Arial", 12))
input_label.pack()

# Input text area
input_area = scrolledtext.ScrolledText(window, width=60, height=10, font=("Arial", 11))
input_area.pack(pady=10)

# Extract button
extract_button = tk.Button(window, text="Extrahovať prvé slovo", command=extract_first_words, font=("Arial", 12, "bold"), bg="#4a76d1", fg="white", padx=10, pady=5)
extract_button.pack(pady=10)

# Output label
output_label = tk.Label(window, text="Výsledné prvé slová:", bg="#e8f0fe", font=("Arial", 12))
output_label.pack()

# Output text area
output_area = scrolledtext.ScrolledText(window, width=60, height=10, font=("Arial", 11))
output_area.pack(pady=10)

# Run app
window.mainloop()