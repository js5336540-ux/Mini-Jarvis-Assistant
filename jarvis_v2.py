import datetime


def greet():
    print("Jarvis: Hello! How are you?")


def tell_time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print("Jarvis:", current_time)


def tell_date():
    current_date = datetime.date.today()
    print("Jarvis:", current_date)


print("Mini Jarvis Started...")

while True:

    command = input("You: ").lower()

    if command == "hello":
        greet()

    elif command == "time":
        tell_time()

    elif command == "date":
        tell_date()

    elif command == "bye":
        print("Jarvis: Goodbye!")
        break

    else:
        print("Jarvis: I don't understand.")