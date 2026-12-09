# Hospital Management System
# Author: Abhishek Bhaleth
# Run with: python Main.py

# Imported Admin, Doctor and Patient

from Admin import Admin
from Doctor import Doctor
from Patient import Patient


def main():
    " Main function "

    # Additional Data needed to use the system
    
    # Demo login (change these if you like)
    admin = Admin('admin', 'admin123', '1 Example Street')

# Doctors (Not real names used for example.)
    doctors = [
        Doctor('John', 'Smith', 'Internal Med.'),
        Doctor('Charlotte', 'linlin', 'Pediatrics'),
        Doctor('Emily', 'Brown', 'Cardiology')
    ]

# Patients used as example

    patients = [
        Patient('Sara', '-', 20, '07012345678', 'B11 4BP'),
        Patient('Mike', '-', 37, '07555551234', 'B2 5HG'),
        Patient('Donna','-', 15, '07123456789', 'B10 0UT')
    ]

    discharged_patients = []

    # Loop for Login if password and admin is incorrect
    
    while True:
        if admin.login():
            running = True
            break
        else:
            print('Incorrect username or password.')
            
# when the code runs this menu will appear

    while running:
        print('\nChoose the operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- Discharge patients')
        print(' 3- View discharged patient')
        print(' 4- Assign doctor to a patient')
        print(' 5- Update admin details')
        print(' 6- Quit')

        op = input('Option: ')

        if op == '1':
            
    # Doctor Management 
    
            admin.doctor_management(doctors)

        elif op == '2':
            
        # viewing the patients 
            
            admin.view_patient(patients)

            while True:
                choice = input('Do you want to discharge a patient (Yes/No): ').lower()

                if choice == 'yes':
                    admin.discharge(patients, discharged_patients)

                elif choice == 'no':
                    break

                else:
                    print('Please answer yes or no.')

        elif op == '3':
            
        # viewing discharged patients
            
            admin.view_discharge(discharged_patients)

        elif op == '4':
            
           # Assigning Doctor
            
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == '5':
            
        # updating admin details
            
            admin.update_details()

        elif op == '6':
            
            
          # quitting the program
           
            print('Program Closed.')
            running = False

        else:
            print('Invalid option. Try again')


if __name__ == '__main__':
    main()



