from pathlib import Path
import os

def readFileandFolder():
    path = Path('')
    items = list(path.glob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")

def createFile():
    try:
        readFileandFolder()
        name = input("Enter the name of your file: ")
        p = Path(name)
        if not p.exists():
            with open(p,'w') as fs:
                data = input("Enter what you want to write inside the file: ")
                fs.write(data)
                print("File created successfully")
        else:
            print("File already exist")    
    except Exception as err:    
        print(f"Exception occured as {err}")

def readFile():
    try:
        readFileandFolder()
        name = input("Enter the name of the file that you want to read: ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
                print("File read successfully")
        else:
            print("File does not exist")
    except Exception as err:
        print(f"Exception occured as {err}")

def updateFile():
    try:
        readFileandFolder()
        name = input("Enter the name of the file that you want to update: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("What you want to update. Choose your option below: ")
            print("1. File name")
            print("2. Append data in file")
            print("3. Overwrite the file")
            option = int(input("Enter your choice: "))

            if option == 1:
                fileName = input("Enter the file name: ")
                p2 = Path(fileName)
                p.rename(p2)
                print("File name updated successfully")
            if option == 2:
                with open(p,'a') as fs:
                    data = input("Enter the data that you want to append: ")
                    fs.write(" "+data)
                    print("Data appended successfully")
            if option == 3:
                with open(p,'w') as fs:
                    data = input("Enter the data: ")
                    fs.write(data)
                    print("Data overwrite successfully")
        else: 
            print("File does not exist")
    except Exception as err:
        print(f"Exception occured as {err}")

def deleteFile():
    try:
        readFileandFolder()
        name = input("Enter the file name that you want to delete: ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("File deleted successfully")
        else:
            print("File does not exist")
    except Exception as err:
        print(f"Exception occured as {err}")

print("Press 1 to create file")
print("Press 2 to read file")
print("Press 3 to update file")
print("Press 4 to delete file")

n = int(input("Enter your choice: "))

if n == 1:
    createFile()
if n == 2:
    readFile()
if n == 3:
    updateFile()
if n == 4:
    deleteFile()