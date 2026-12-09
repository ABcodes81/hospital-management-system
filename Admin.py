from Doctor import Doctor


class Admin:
    
    "A class with Admin operations"

    def __init__(self, username, password, address=''):
        self.__username = username
        self.__password = password
        self.__address = address


    def view(self, items):
        for i, item in enumerate(items):
            print(f'{i + 1:3}|{str(item)}')




    def login(self):
        print("-----Login Menu-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')



        if username == self.__username and password == self.__password:
            print('Login successful')
            return True
        else:
            print('Incorrect login details')
            return False  



    def find_index(self, index, items):
        return index in range(len(items))



    def get_doctor_details(self):
        first_name = input('Enter first name: ')
        surname = input('Enter surname: ')
        speciality = input('Enter speciality: ')
        return first_name, surname, speciality



    def doctor_management(self, doctors):
        print("-----Doctor Management-----")
        print('1 - Register')
        print('2 - View')
        print('3 - Update')
        print('4 - Delete')

        choice = input('Choose option: ')



        if choice == '1':
            first, surname, spec = self.get_doctor_details()

            for d in doctors:
                if d.get_first_name() == first and d.get_surname() == surname:
                    print('Doctor already exists')
                    return



            doctors.append(Doctor(first, surname, spec))
            print('Doctor registered')


        elif choice == '2':
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)


        elif choice == '3':
            self.view(doctors)
            try:
                index = int(input('Enter doctor ID: ')) - 1
                if not self.find_index(index, doctors):
                    print('Invalid ID')
                    return
            except ValueError:
                print('Invalid input')
                return


            print('1 First name')
            print('2 Surname')
            print('3 Speciality')
            field = input('Choose field: ')


            if field == '1':
                doctors[index].set_first_name(input('New first name: '))
            elif field == '2':
                doctors[index].set_surname(input('New surname: '))
            elif field == '3':
                doctors[index].set_speciality(input('New speciality: '))
            else:
                print('Invalid option')

        elif choice == '4':
            self.view(doctors)
            try:
                index = int(input('Enter doctor ID: ')) - 1
                if self.find_index(index, doctors):
                    doctors.pop(index)
                    print('Doctor deleted')
                else:
                    print('Invalid ID')
            except ValueError:
                print('Invalid input')

        else:
            print('Invalid choice')

    def view_patient(self, patients):
        print('ID |          Full Name        |    Doctor | Age |    Mobile |  Postcode')
        self.view(patients)


    def assign_doctor_to_patient(self, patients, doctors):
        self.view(patients)

        try:
            p_index = int(input('Enter patient ID: ')) - 1
            if not self.find_index(p_index, patients):
                print('Invalid patient ID')
                return
        except ValueError:
            print('Invalid input')
            return

        patients[p_index].print_symptoms()

        self.view(doctors)

        try:
            d_index = int(input('Enter doctor ID: ')) - 1
            if not self.find_index(d_index, doctors):
                print('Invalid doctor ID')
                return
        except ValueError:
            print('Invalid input')
            return

        patients[p_index].set_doctor(doctors[d_index])
        doctors[d_index].add_patient(patients[p_index])
        print('Doctor assigned')


    def discharge(self, patients, discharged):
        try:
            index = int(input('Enter patient ID: ')) - 1
            if self.find_index(index, patients):
                discharged.append(patients.pop(index))
                print('Patient discharged')
            else:
                print('Invalid ID')
        except ValueError:
            print('Invalid input')

    def view_discharge(self, discharged):
        print('ID |          Full Name           |      Doctor      | Age | Mobile | Postcode')
        self.view(discharged)

    def update_details(self):
        print('1 Username')
        print('2 Password')
        print('3 Address')

        try:
            choice = int(input('Choose option: '))
        except ValueError:
            print('Invalid input')
            return

        if choice == 1:
            self.__username = input('New username: ')
        elif choice == 2:
            new_pass = input('New password: ')
            if new_pass == input('Confirm password: '):
                self.__password = new_pass
        elif choice == 3:
            self.__address = input('New address: ')
        else:
            print('Invalid option')
