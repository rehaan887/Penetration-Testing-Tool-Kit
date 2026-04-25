from core import menu

if __name__ == "__main__":
    while True:
        menu.show_menu()
        choice = input("Select option: ")
        if not menu.handle_choice(choice):
            break