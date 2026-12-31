# def add_two_numbers(num1, num2):
#     try:
#         return num1 + num2
#     except Exception as e:
#         print(e, "error occured")
#         return e


# def subtract_two_numbers(num1, num2):
#     try:
#         return num1 - num2
#     except Exception as e:
#         print(e, "error occured")
#         return e


    #hospital management system
def hospital_management_system():
        print("Welcome to the Hospital Management System")
        print("1. Add Patient")
        print("2. View Patient")
        print("3. Update Patient")
        print("4. Delete Patient")


        choice = input("Enter your choice: ")
        if(choice == "1"):
            add_patient()
        elif(choice == "2"):
            view_patients()
        elif(choice == "3"):
            update_patient()
        elif(choice == "4"):
            delete_patient()
        else:
            print("Invalid choice")
        hospital_management_system()    

def add_patient():
            """
            Function to add a patient to the hospital management system"""

            try:
                name = input("Enter patient name: ")
                illness = input("Enter patient illness: ")
                patient = {
                    "name": name,
                    "illness": illness
                }
                patients.append(patient)
                print(f"Patient {name} added successfully")
                hospital_management_system()
            except Exception as e:
                print(e, "error occured")
       


def view_patients():
        """
        Function to view all patients in the hospital management system
        """
        try:
            if not patients:
                print("No patients found")
            else:
                for patient in patients:
                    print(f"Patient Name: {patient['name']}, Patient Illness: {patient['illness']}")
        except Exception as e:
            print(e, "error occured")
        hospital_management_system()
    
def update_patient():
        """
        Function to update a patient in the hospital management system
        """
        try:
            name = input("Enter patient name to update: ")
            for patient in patients:
                if patient["name"] == name:
                    illness = input("Enter new illness: ")
                    patient["illness"] = illness
                    print(f"Patient {name} updated successfully")
                    break
            else:
                print(f"Patient {name} not found")
        except Exception as e:
            print(e, "error occured")
        hospital_management_system()

def delete_patient():
        """
        Function to delete a patient from the hospital management system
        """
        try:
            name = input("Enter patient name to delete: ")
            for patient in patients:
                if patient["name"] == name:
                    patients.remove(patient)
                    print(f"Patient {name} deleted successfully")
                    break
            else:
                print(f"Patient {name} not found")
        except Exception as e:
            print(e, "error occured")
        hospital_management_system()
    
    
patients = []
hospital_management_system()

