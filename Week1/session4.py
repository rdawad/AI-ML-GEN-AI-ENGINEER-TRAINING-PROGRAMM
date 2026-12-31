## python functions

def show_name(f_name, last_name):
    """Define the function and its arguments"""
    print(f"Hello there: {f_name} {last_name}")
    return f"Hello there: {f_name} {last_name}"

def another_function():
    """some doc string"""
    # did some work 100s of lines of code

    print(1000)
    return 2000

def data_transformation(data):
    """some doc string"""
    # did some work 100s of lines of code
    try:
        if "sam" in data:
            return "sam is present"
        else:
            return "sam is not present"
    except Exception as e:
        print(f"exception error: {e}")
        return e

var = another_function()
print(var)

show_name("john", "doe")

try:
    data = data_transformation(123, 2342)
    print(data)
except Exception as e:
    print(f"exception error: {e}")


val = 1
var2 = 0

try:
    res = val / var2
    print(res, "result of division")
except Exception as e:
    print(f"exception error: {e}")


def add_two_number(a,b):
    try:
        return a+b
    except Exception as e:
        print(f"exception error: {e}")
        return e

def subtract_two_number(a,b):
    try:
        return a-b
    except Exception as e:
        print(f"exception error: {e}")
        return e

## hospital managemt system  CRUD operations
patients = []
def hospital_management_system():
    print("Welcome to hospital management system")
    print("1. Add patient")
    print("2. View patient")
    print("3. Update patient")
    print("4. Delete patient")

    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patient()
    elif choice == "3":
        update_patient()
    elif choice ==  "4":
        delete_patient()
    else:
        print("invalid input given")
        hospital_management_system()


def add_patient():
    """a create method to add patient"""
    try:
        name = input("enter patient first name and last name")
        illness = input("enter patients illness")
        patient = {"name":name, "illness": illness}
        patients.append(patient)
        print(f"Patient {name} added successfully")
        hospital_management_system()
    except Exception as e:
        return e    

def view_patient():
    """a read method to view patient"""
    try:
        if not patients:
            print("Patient is not available in system")
        else:
            for patient in patients:
                print(f"Name: {patient['name']}, illness: {patient['illness']}")
    except Exception as e:
        return e
    hospital_management_system()

def update_patient():
    """an update method to update patient"""
    try:
        if not patients:
            print("Patient is not available in system")
        else:
            name = input("enter patient first name and last name")
            found = False
            for patient in patients:
                if patient["name"] == name:
                    new_illness = input("enter new value to update")
                    patient["illness"] = new_illness
                    print("patient is updated")
                    found = True
                    break
            if not found:
                print("patient not found")
    except Exception as e:
        return e
    hospital_management_system()

def delete_patient():
   """a delete method to delete patient"""
   try:
        if not patients:
            print("Patient is not available in system")
        else:
            name = input("enter patient first name and last name")
            found=False
            for patient in patients:
                if patient["name"] ==name:
                  patients.remove(patient)
                  #new_illness=input("enter new value to update")
                  #patient["illness"] = new_illness
                  print("patient is deleted")
                  found=True
                  break 
            if not found:
                 print("patient not found")  
   except Exception as e:              
        return e
   hospital_management_system()    


hospital_management_system()

# write delte and update method also 
# catch the data for running session