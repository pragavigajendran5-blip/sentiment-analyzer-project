import tkinter as tk
from textblob import TextBlob

def send_message():
    user_input = entry.get()
    
    if user_input == "":
        return
    
    chat_area.insert(tk.END, "You: " + user_input + "\n")
    
    analysis = TextBlob(user_input)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        response = "Positive 😊"
    elif polarity < 0:
        response = "Negative 😔"
    else:
        response = "Neutral 😐"
    
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")
    
    entry.delete(0, tk.END)

# Create window
root = tk.Tk()
root.title("AI Chatbot")

# Chat display
chat_area = tk.Text(root, height=20, width=50)
chat_area.pack()

# Input field
entry = tk.Entry(root, width=40)
entry.pack()

# Send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack()

root.mainloop()