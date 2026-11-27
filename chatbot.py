import random
print("Hello!Welcome to chatbot. How can I assist you today?")
name = input("Please enter your name: ")

print("nice to meet you,"+name+"!")
print("i am chatbot. I can help you with various tasks and answer your questions.")

age = input("Please enter your age: ")

print("Wow! You are "+age+" years old. That's great!")
print("lets start how do you feel today today")
def chatbot_response(responses):
       reply = random.choice(responses)
       print("Chatbot: " + reply)

while True:

  message = input("you: ")
  message = message.lower().strip()
#Greetings and responses based on user input

  if  message in ["hello","hey"]:
        responses =[
              "Hello! How are you doing today",
              "Hey there! Nice to meet you",
              "Hi welcome back!",
              "Hello! it's wonderful to chat with you."
        ]
        chatbot_response(responses)
 #Asking how the chatbot is doing and responding to the user input
  elif  message in ["how are you","how are you doing"]:
        responses =[
              "I am doing great! thanks for asking",
              "I am doing well, thank you for asking!",
              "I am doing fantastic! How about you?"
        ]
        chatbot_response(responses)
        #Happy response to the user input

  elif  message in ["happy","i am happy","i am very happy"]:
        responses=[
              "that's wonderful to hear! keep up the good vibes",
              "that's great to hear , maybe tell me how your day has been",
              "fantastic if you are happy i am happy too."
        ]
        chatbot_response(responses)
#Sadness response to the user input
  elif  message in ["sad","i am sad","i feel down today"]:
        responses = [
              "i am sorry to hear that you are sad i hope you'll feel better soon if there is anything i can do to help please let me know",
              "Hope everything's okay what can i do to help?",
              "Is there any way i can be of assistance to help brighten up your day"
        ]
        chatbot_response(responses)
#Anger response to the user input
  elif  message in ["angry","i am angry"]:
        responses =[
              "Let's a moment to get a breather before anything , i would like you to take four deep breathes then we can continue",
              "Lets take it slow what happened that made you so angry?",
              "Before you do anything i recommened taking five minutes without entering your phone or doing anything recless"
        ]
        chatbot_response(responses)
#Excited response to the user input
  elif  message in ["excited","best day of my life"]:
       responses =[
             "that's great new's and you know what if you are happy then i am happy",
             "So mind telling me how your day went that made it so exciting",
             "That's wonderful i excited for you don't leave me in suspence go on  tell me how your day went"
       ]
       chatbot_response(responses)
# Thank you response to the user input
  elif message in ["thank you"]:
        responses =[
              "your are very much welcome",
              "thank you too for sharing with me about your day",
              "It's been a pleasure,"
        ]
        chatbot_response(responses)
        #bored response to the user input
  elif  message in["bored"]:
            responses =[
                  "I understand how you feel, maybe we can play a game or have a conversation to pass the time",
                  "Boredom can be tough, but we can find something fun to do together. What are your interests?",
                  "Let's find something interesting to do! Do you want to chat about a topic or play a game?"
            ]
            chatbot_response(responses)
#Goodbye response to the user input
  elif  message in["bye","goodbye","exit"]:
        responses =[
              "Bye and i hope to see you soon",
              "Goodbye and have a great day",
              "Have a lovely day"
        ]
        chatbot_response(responses)
        break
# Default response for unrecognized input
  else :
        responses = [
            "I'm sorry, I didn't understand that. Can you please rephrase or ask something else?",
            "Could you please clarify what you mean?",
            "I'm not sure I understand. Can you provide more details or ask a different question?",
            "Tell me more about that, I'm here to help!"
        ]
        chatbot_response(responses)