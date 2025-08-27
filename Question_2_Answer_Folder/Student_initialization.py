import os
import csv
'''
**Exercise 2: Enhance the Student Class**

Add functionality to the Student class to:

- Track courses the student is enrolled in
- Allow students to enroll in or drop courses
- Calculate GPA based on letter grades
'''
class FUPRE_CHE_Students_200_level:
    #Student object shouldn’t dig through CSVs every time; it should look things up quickly
    # fupre_student_name_and_id = {
    #     }
        
    # fupre_CHE_100_level_courses = {
    # }

    # fupre_CHE_200_level_courses = {   
    # }

    fupre_all_200_level_students = []
    
    def __init__(self, full_name, matric_number, student_enrolled_courses): 
        self.full_name = full_name
        self.matric_number = matric_number
        self.student_enrolled_courses = student_enrolled_courses

        FUPRE_CHE_Students_200_level.fupre_all_200_level_students.append(self)

        #Actions to execute
    @classmethod
    def instantiate_studentname_id_csv(cls):
        current_folder1 = os.path.dirname(__file__) ## Gets the current file's directory
        file_path1 = os.path.join(current_folder1, "FUPRE_CHE_200_LEVEL_STUDENTS.csv")
        '''
        In plain English: encoding='utf-8' tells Python how to read/write letters in the file.

        Computers store text as bytes. An encoding is the “alphabet key” that turns those bytes into real characters.

        UTF-8 is the modern, worldwide alphabet key. It understands virtually every character: English, accents (é, ọ, ṣ), the naira sign (₦), emojis, etc.

        Why you should care

        If you don’t specify an encoding, Python uses your computer’s default (e.g., Windows often uses cp1252). That can make names with accents or Nigerian characters show up as � or cause UnicodeDecodeError
        '''
        with open(file_path1, 'r', newline = '', encoding = 'utf-8') as FC2LS:
            reader = csv.DictReader(FC2LS, skipinitialspace=True)
            student_names_and_id = list(reader)

            for each_student_names_and_id in student_names_and_id:
                # I did this in case my file is huge to process row now and forget it (uses very little memory)
                firstname = (each_student_names_and_id.get('STUDENT FIRST NAME') or '').strip()
                surname = (each_student_names_and_id.get('STUDENT SURNAME') or '').strip()
                matric_number = (each_student_names_and_id.get('STUDENT MATRIC/REGISTRATION NUMBER') or '').strip()
                if not (firstname and surname and matric_number):
                    continue
                full_name = f"{firstname} {surname}"
                cls(full_name, matric_number, {})
        return cls.fupre_all_200_level_students
    


    def __repr__(self):
        
        return f"Name = {self.full_name}, Matric Number = {self.matric_number}"


FUPRE_CHE_Students_200_level.instantiate_studentname_id_csv()
print(FUPRE_CHE_Students_200_level.fupre_all_200_level_students)
