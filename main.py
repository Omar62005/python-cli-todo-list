from storage import add_tasks, view_tasks, mark_completed, deleted
def main():
    while True:
        print("1 => Add Task ")
        print("2 => View Task")
        print("3 => Mark Task as completed")
        print("4 => Delete a Task")
        print("5 => Quit")
        try :
            option = int(input("Choose option : "))
            if option ==  5:
                print('Thank You !!!')
                break
            else:
                filename = input("Enter file name : ")
                filename += '.json'
                if option == 1:
                    add_tasks(filename)
                if option == 2:
                    view_tasks(filename)
                if option == 3:
                    mark_completed(filename)
                if option == 4:
                    deleted(filename)
        except ValueError:
            print("Invalid Option , Enter a number please")


if __name__ == "__main__":
    print("====== Task Manager =======")
    main()