print("Hello!Welcome to chatbot. How can I assist you today?")
name = input("Please enter your name: ")

print("nice to meet you,"+name+"!")
print("i am chatbot. I can help you with various tasks and answer your questions.")

age = input("Please enter your age: ")

print("Wow! You are "+age+" years old. That's great!")
print("lets start what can i do for you today")

while True:

 message = input("you: ")
 message = message.lower().strip()

 if message =="hello" or message  =="hi":
        print("Chatbot :how are you ,how are you doing today?")

 elif message == "how are you ,how are you doing today?":
        print("Chatbot :i am doing great! thanks for asking.")

 elif message == "i am happy" or message =="i happy today" or message =="Happy":
        print("chatbot :i am glad you are doing well. keep up the good vibes 🤟")

 elif message == "sad" or message == "i am feeling sad today" or message == "i am feeling kinda sad":
        print("chatbot : i am sorry to hear that ,if you are ready we can talk about what's making you sad or whenever you are ready ")

 elif message == "angry" or message == "today i feel quite angry" or message =="today  has not been a good day ":
        print("Chatbot : let's take sometime to breath and relax , take three deep breathes then we can talk whenever you are ready")

 elif  message == "excited" or message == "This day has been  good day to me" or message =="The best day ever😎":
        print("Chatbot : That great news! i'm happy for you would you like to talk about what made your day exiting")

 elif message == " Thank you ":
        print("Your very much welcome😊, is there anything you would like me to do for you")

 elif message =="bye":
        print("chatbot: Goodbye🖐️   "+name+"!Have a great day.")
        break

 else :
        print ("let's get right to business!")