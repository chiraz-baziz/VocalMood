from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Clearing background noise...")
    recognizer.adjust_for_ambient_noise(source,duration=1) #clear the background noises before starting to record
    print("Waiting for your message...")
    recordedaudio = recognizer.listen(source)
    print("Done recording :)")

text = ""
try:
    print("Printing your recorded message...")
    text = recognizer.recognize_google(recordedaudio,language="en-US")
    print("Your message: {}".format(text))
except Exception as ex:
    print(ex)


#Sentiment analysis

if text: 
    analyser = SentimentIntensityAnalyzer()
    score=analyser.polarity_scores(text)

    compound = score["compound"]
    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    print(f"Sentiment is: {sentiment} with a score of: {score}")  
