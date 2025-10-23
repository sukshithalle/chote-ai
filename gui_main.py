import tkinter as tk
from tkinter import scrolledtext
from src.core.nlp_brain import process_command
from src.core.voice_input import listen

root = tk.Tk()
root.title("Chote AI Desktop Assistant")
root.geometry("500x600")
root.resizable(False, False)

chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_box.config(state=tk.DISABLED)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=10, fill=tk.X)

def display_message(sender, message):
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, f"{sender}: {message}\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.see(tk.END)
def start_listening():
    query = listen()
    if query:
        display_message("You (voice)", query)
        result = process_command(query)
        if result == "exit":
            root.destroy()
            return
        display_message("Chote", "Command processed.")
        
voice_btn = tk.Button(root, text="🎤 Speak", command=start_listening)
voice_btn.pack(pady=5)


def send_query(event=None):
    query = entry.get().strip()
    if not query:
        return
    display_message("You", query)
    entry.delete(0, tk.END)

    result = process_command(query)
    if result == "exit":
        root.destroy()
        return
    display_message("Chote", "Processing complete. Check your speaker for response.")  # voice feedback handled by speak()
    
send_btn = tk.Button(root, text="Send", command=send_query)
send_btn.pack(pady=5)

root.bind("<Return>", send_query)

display_message("Chote", "Hello! I’m Chote AI — ready to chat.")
root.mainloop()
