
def add(next_id):
    """Function to add new task"""
    mydict = {}
    mydict['Title'] = input("Enter Title of task : ")
    mydict['ID'] = next_id
    mydict['Completed'] = False
    return mydict

def update():
    while True:
        try:
            id = int(input("Enter Id of task you want to mark as complete : "))
            return id
        except ValueError:
            print("Please enter number")

def delete():
    while True:
        try:
            id = int(input("Enter id of task you want to delete : "))
            return id 
        except ValueError:
            print("Please enter number")



if __name__ == "__main__":
    pass

    







