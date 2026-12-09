# Test Table

Demo login used: `admin` / `admin123`.

| Test No | Testing Information | Input | Expected Outcome | Actual Output | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | Admin login (correct details) | `admin` and `admin123` | Login successful and admin menu appears | Admin menu appears | Pass |
| 2 | Admin login (incorrect details) | `admin` and a wrong password | Invalid information message | System asks for the details again | Pass |
| 3 | Invalid menu option | Log in, then enter `9` | "Invalid option. Try again" | Menu is shown again | Pass |
| 4 | View doctors | Option 1, then option 2 | Doctor list appears | List appears, menu is shown again | Pass |
| 5 | Register a new doctor | Option 1, then option 1 | Asks for doctor details | Asks for first name, surname and speciality, then adds the doctor | Pass |
| 6 | Update doctor details | Option 1, then option 3 | Asks which doctor and which detail to change | Asks for the doctor ID, then first name, surname or speciality | Pass |
| 7 | Delete doctor | Option 1, then option 4 | Asks which doctor to delete | Asks for the doctor ID and deletes that doctor | Pass |
| 8 | Discharge patient (valid) | Option 2, answer yes, enter a valid ID | Patient removed and added to discharged list | Patient is discharged | Pass |
| 9 | Discharge patient (invalid) | Option 2, answer yes, enter an invalid ID | "Invalid ID" message | "Invalid ID" shown | Pass |
| 10 | View discharged patients | Option 3 | Discharged list displayed | List is displayed | Pass |
| 11 | Assign a doctor to a patient | Option 4, patient ID, doctor ID | Doctor assigned to the patient | Doctor shows against the patient | Pass |
| 12 | Assign doctor (invalid ID) | Option 4, enter an ID that does not exist | Error message | "Invalid ID" shown | Pass |
| 13 | Update admin details | Option 5 | Admin details updated | Options for username, password and address appear | Pass |
| 14 | Assign the same doctor to the same patient | Repeat option 4 with the same IDs | Doctor reassigned | Doctor is assigned again | Pass |
| 15 | Quit program | Option 6 | "Program Closed." message | Message appears and the program exits | Pass |
