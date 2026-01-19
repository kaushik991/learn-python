# we are making a daily dairy log..

def add_entry():
    with open("diary.text","a") as file:
        entry=input("Write your entry : ")
        file.write(entry+"\n")
        print("✅ Entry is done.")

def read_diary():
    try:
        with open("diary.text","r") as file:
            print("\n📔 Your diary:")
            print(file.read())
    except FileNotFoundError:
        print("❌ No diary entry found:")


def diary_menu():
    while (True):
        print("\n----Daily diary log---")
        print("1. Add entry")
        print("2. Read diary")
        print("3. EXit")

        choice=input("Enter your choce: ")
        
        if choice=='1':
            add_entry()
        elif choice=='2':
            read_diary()
        elif choice=='3':
            print("👋 EXiting Diary.")
        else:
            print("❗Invalid choice. Try again.")
            
#  run the main menuto execute the pogramms.
diary_menu()


