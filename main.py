from controllers import BankController

def main():
    # Создаем контроллер, который внутри себя создаст View и Model
    app = BankController()
    
    while True:
        # 1. Показываем меню и получаем выбор
        choice = app.view.show_menu()
        
        # 2. Передаем выбор в контроллер для обработки
        if choice == "1":
            app.create_account()
        elif choice == "4":
            app.make_transfer()
        elif choice == "5":
            app.show_transaction_history()
        elif choice == "6":
            app.save_and_exit()
            break
        else:
            app.view.show_message("Invalid option, try again.")

if __name__ == "__main__":
    main()