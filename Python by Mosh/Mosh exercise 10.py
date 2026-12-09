command = ""
while True :
    command = input("> ").lower()
    if command == "start" :
        print("Car is started...")
    elif command == "stop" :
        print("Car is stopped")
    elif command == "quit" :
        break
    else :
        print("Sorry , I don't understand that...")