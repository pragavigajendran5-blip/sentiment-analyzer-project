from textblob import TextBlob

print("Simple Sentiment Chatbot 🤖")
print("Type 'exit' to stop\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == 'exit':
        print("Chatbot: Goodbye 👋")
        break

    analysis = TextBlob(user_input)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        print("Chatbot: Positive 😊")
    elif polarity < 0:
        print("Chatbot: Negative 😔")
    else:
        print("Chatbot: Neutral 😐")