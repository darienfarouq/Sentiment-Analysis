from textblob import TextBlob

print("Sentiment Analysis AI 🤖")
print("Type 'exit' to stop")

while True:
    text = input("Enter text: ")

    if text.lower() == "exit":
        print("Bye 👋")
        break

    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        print("Positive 😊")
    elif polarity < 0:
        print("Negative 😡")
    else:
        print("Neutral 😐")