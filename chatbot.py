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

def guessing_game():
    secret_number = random.randint(1,10)
    attempts = 0
    max_attempts = 5

    print("Offibot: I have picked a number between 1 and 10.")
    print("Offibot: Try to guess my number!")
    
    while attempts < max_attempts:
     guess = int(input("Your guess: "))
     attempts += 1

     if guess == secret_number:
       print("Offibot: Congratulations! You Guessed correctly!")
       print(f"Offibot: It took you {attempts} attempts!.")
       break
  
     elif   guess < secret_number:
       print("Offibot: Your guess is too low. Try again!")

     else:
       print("Offibot: Your guess is too high. Try again!")
    if attempts == max_attempts and guess != secret_number:
        print(f"Offibot: Sorry, you've used all your attempts. The correct number was {secret_number}. Better luck next time!")

last_feeling = None
while True:

  message = input("you: ")
  message = message.lower().strip()
#Greetings and responses based on user input

  if   "hello" in message.split() or "hi" in message.split() or "hey" in message.split():
        responses =[
              "Hello! How are you doing today",
              "Hey there! Nice to meet you",
              "Hi welcome back!",
              "Hello! it's wonderful to chat with you."
        ]
        chatbot_response(responses)
 #Asking how the chatbot is doing and responding to the user input
  elif  "how are you" in message or "how's it going" in message:
        if last_feeling is not None:
            responses = [
               f"I'm doing well, thank you for asking! How about you? I remember you mentioned feeling {last_feeling} earlier.",
                f"I'm great! Thanks for asking. How are you feeling today? Last time you said you were {last_feeling}.",
                f"I'm fantastic! How about you? I recall you mentioned feeling {last_feeling} before."
            ]
        else:
            responses =[
                  "I am doing great! thanks for asking",
                  "I am doing well, thank you for asking!",
                  "I am doing fantastic! How about you?"
            ]
        chatbot_response(responses)
        #Happy response to the user input

  elif  "happy" in message.split() :
        last_feeling="happy"
        responses=[
              "that's wonderful to hear! keep up the good vibes",
              "that's great to hear , maybe tell me how your day has been",
              "fantastic if you are happy i am happy too."
        ]
        chatbot_response(responses)
#Sadness response to the user input
  elif  "sad" in message.split() or "i am sad" in message.split() or "i feel down today" in message.split():
        last_feeling="sad"
        responses = [
              "i am sorry to hear that you are sad i hope you'll feel better soon if there is anything i can do to help please let me know",
              "Hope everything's okay what can i do to help?",
              "Is there any way i can be of assistance to help brighten up your day"
        ]
        chatbot_response(responses)
#Anger response to the user input
  elif  "angry" in message.split() or "i am angry" in message.split():
        last_feeling="angry"
        responses =[
              "Let's take a moment to get a breather before anything , i would like you to take four deep breathes then we can continue",
              "Lets take it slow what happened that made you so angry?",
              "Before you do anything i recommened taking five minutes without entering your phone or doing anything recless"
        ]
        chatbot_response(responses)
#Excited response to the user input
  elif  "excited" in message.split() or "best day of my life" in message.split()    :
       last_feeling="excited"
       responses =[
             "that's great new's and you know what if you are happy then i am happy",
             "So mind telling me how your day went that made it so exciting",
             "That's wonderful i excited for you don't leave me in suspence go on  tell me how your day went"
       ]
       chatbot_response(responses)
# Thank you response to the user input
  elif "thank you" in message:
        responses =[
              "your are very much welcome",
              "thank you too for sharing with me about your day",
              "It's been a pleasure,"
        ]
        chatbot_response(responses)
        #bored response to the user input
  elif "game" in message.split() or "play" in message.split():
            responses =[
                      "Sure! Let's play a guessing game. I will think of a number between 1 and 10, and you have to guess it.",
                      "Great! Let's play a game. I will pick a number between 1 and 10, and you have to guess it.",
                      "Awesome! Let's play a guessing game. I will choose a number between 1 and 10, and you have to guess it."
                ]
            chatbot_response(responses)
            guessing_game()
  elif  "bored" in message.split():
            responses =[
                  "I understand how you feel, maybe we can play a game or have a conversation to pass the time",
                  "Boredom can be tough, but we can find something fun to do together. What are your interests?",
                  "Let's find something interesting to do! Do you want to chat about a topic or play a game?"
            ]
            chatbot_response(responses)
#Goodbye response to the user input
  elif  "bye" in message.split() or "goodbye" in message.split() or "exit" in message.split():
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

 