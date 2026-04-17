from pathlib import Path
import os 

def read_file_and_folders ():
    path = Path('')
    items = list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")



def createfile ():
    try:
        read_file_and_folders()
        name = input("Please tell your file name :-")
        p = Path(name)
        if not  p.exists() :
            with open(p,"w") as fs:
                data = input("What you want to write in this file  ")
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY")
        else:
            print("this file alrady exist")
    
    except Exception as err:
        print(f"An err occer  {err}")



def readfile():
    try:
        read_file_and_folders()
        name = input("Which file you want to read")
        p = Path(name)
        if p.exists and p.is_file:
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            print("File readed successfully ")
        else:
            print(" THe file dose not exiting ")
    except Exception as err:
        print(f"An error occer as {err}")



def updatefile():
    try:
        read_file_and_folders()
        name = input(" Tell whch file you want to update ")
        p = Path(name)
        if p.exists and p.is_file:
            print("Press 1 for change the name  of your file ")
            print("Press 2 for overwriting of your file ")
            print("Press 3 for appending some content in your file ")


            res = int (input("Please tell your responce  :"))

            if res == 1:
                name2 = input("Please tell your new  file name")
                p2 = Path(name2)
                p.rename(p2)
            print("completed ")
            if res == 2:
                with open (p, 'w') as fs :
                    data = input("Tell what you want to write this is over write the data")
                    fs.write(data)
                print("completed ")
            if res == 2:
                with open (p, 'a') as fs :
                    data = input("Tell what you want to append ")
                    fs.write(""+data)
                print("completed ")
    except Exception as err:
        print("As error occer {err}")




def deletingfile():
    try:
        read_file_and_folders()
        name = input("Tell which file you want to delite")
        p = Path(name)
        if p.exists and p.is_file:
            os.remove(p)
            print("Fli deteting successfully ")
        else:
            print("No such file exite ")
    except Exception as err:
        print(f"As error occer {err}")

print("press 1 for creating file :-")
print("press 2 for reading file :-")
print("press 3 for updating file :-")
print("press 4 for deleting file :-")


check = int(input("Please tell your respone :-"))


if check == 1:
    createfile()

if check == 2:
    readfile()
if check == 3 :
    updatefile()
if check == 4:
    deletingfile()

    