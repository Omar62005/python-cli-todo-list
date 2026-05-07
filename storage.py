from tasks import add,update,delete
import os
import json

def load_tasks(filename):
    """ This function checks if file doesnot exist , it will create one and return an empty list 
    else if file exists it will read data from file and return it """
    if not os.path.exists(filename):
        with open(filename, 'w') as file:
            json.dump([], file)
        return []
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
            return data
    except : # if file is empty prevent crashing
        return []
    

def save(filename,tasks):
    """Function to save data to json file """
    with open(filename,'w') as file:
        json.dump(tasks,file)
    return "Change is confirmed"



def add_tasks(filename):
    """This function saves new added tasks to json file """
    tasks = load_tasks(filename)
    if tasks:
        # 1: This line loops over list and extract values of ID key 
        # 2: find maximum key then add 1 to avoid duplicates
        next_id = max(task['ID'] for task in tasks ) + 1
    else:
        next_id = 1
    tasks.append(add(next_id))
    print(save(filename,tasks))


def view_tasks(filename):
    """Function to view all tasks"""
    tasks = load_tasks(filename)
    if tasks : 
        for task in tasks:
            for key,value in task.items():
                print(f"{key} : {value}")
            print('==========================')
    else:
        print([])

def mark_completed(filename):
    """Function to mark tasks as completed"""
    tasks = load_tasks(filename) # load tasks
    if not tasks:
        print('File is empty')
    else:
        view_tasks(filename) # show tasks for user in order to choose 
        id = update()
        for task in tasks:
            if task['ID'] == id:
                if task['Completed'] != True:
                    task['Completed'] = True
                    print(save(filename,tasks)) # save data to json file after edits 
                    break
                else:
                    print("Task is already Completed")
                    break
        else:
            print("Id not found")

    

def deleted(filename):
    """Function to delete a task"""
    tasks = load_tasks(filename)
    if not tasks:
        print("File is empty ")
    else:
        view_tasks(filename)
        id = delete()
        for task in tasks:
            idx = tasks.index(task)
            if task['ID'] == id:
                tasks.pop(idx)
                print(save(filename,tasks))
                break
        else:
            print("Id not found")


if __name__ == "__main__":
    pass






