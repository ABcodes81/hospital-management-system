class Patient:
    "Patient class"

    def __init__(self, first_name, surname, age, mobile, postcode):
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__symptoms = []
        self.__doctor = "None"

    #  Basic Info 
    def full_name(self):
        return self.__first_name + " " + self.__surname

    def get_doctor(self):
        return self.__doctor

    # Doctor Linking 
    def set_doctor(self, doctor):
        self.__doctor = doctor.full_name()

    #  Symptoms 
    def add_symptom(self, symptom):
        self.__symptoms.append(symptom)

    def print_symptoms(self):
        if len(self.__symptoms) == 0:
            print("No symptoms recorded")
        else:
            for symptom in self.__symptoms:
                print("-", symptom)

    # Display 
    def __str__(self):
        return (
            f"{self.full_name():^30}|"
            f"{self.__doctor:^30}|"
            f"{self.__age:^5}|"
            f"{self.__mobile:^15}|"
            f"{self.__postcode:^10}"
        )
