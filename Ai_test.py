# import ollama

# print("Chat with llama3.1 (type 'exit' to quit)")
# messages = []

# while True:
#     user_input = input("You: ")
#     if user_input.lower() == "exit":
#         break

#     messages.append({"role": "user", "content": user_input})

#     response = ollama.chat(model="llama3.1", messages=messages)
#     reply = response["message"]["content"]

#     print("AI:", reply)
#     messages.append({"role": "assistant", "content": reply})


import tkinter as tk
from tkinter import scrolledtext
import ollama
import threading

messages = []

def send_message():
    user_input = entry.get()
    if not user_input.strip():
        return
    entry.delete(0, tk.END)

    chat_box.insert(tk.END, f"You: {user_input}\n")
    messages.append({"role": "user", "content": user_input})

    chat_box.insert(tk.END, "AI: thinking...\n")
    chat_box.see(tk.END)

    threading.Thread(target=get_response).start()

def get_response():
    response = ollama.chat(model="llama3.1", messages=messages)
    reply = response["message"]["content"]
    messages.append({"role": "assistant", "content": reply})

    # Remove "thinking..." line and add real reply
    chat_box.delete("end-2l", "end-1l")
    chat_box.insert(tk.END, f"AI: {reply}\n\n")
    chat_box.see(tk.END)

root = tk.Tk()
root.title("My AI Agent")
root.geometry("500x600")

chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, state="normal")
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry_frame = tk.Frame(root)
entry_frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(entry_frame)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
entry.bind("<Return>", lambda e: send_message())

send_btn = tk.Button(entry_frame, text="Send", command=send_message)
send_btn.pack(side=tk.RIGHT, padx=5)

root.mainloop()