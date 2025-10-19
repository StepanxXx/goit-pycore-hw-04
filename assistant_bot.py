def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    if name in contacts:
        return f"A contact with that name \"{name}\" already exists. Change this contact (yes/no)? "
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact updated."

def chenge_or_ignore_phone(contacts, args, msg):
    while True:
        user_input = input(msg)
        cmd = parse_input(user_input)
        if cmd[0] == "yes":
            print(change_contact(args, contacts))
            break
        elif cmd[0] == "no": break
        else: print("Invalid command.")

def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    return "Contact is not exists."

def show_all(contacts):
    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        
        elif command == "hello":
            print("How can I help you?")
        
        elif command == "add":
            result = add_contact(args, contacts)
            if result == "Contact added.":
                print(result)
            else:
                chenge_or_ignore_phone(contacts, args, result)
        
        elif command == "change":
            print(change_contact(args, contacts))

        
        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))
        
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
