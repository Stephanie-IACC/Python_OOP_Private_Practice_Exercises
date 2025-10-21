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

    fupre_all_200_level_students = []
    fupre_200level_courses = {}
    fupre_100level_courses = {}
    fupre_200levelstudent_elective = {}
    fupre_CGPA_Scale = {}
    
    def __init__(self, full_name, matric_number, programme, level): 
        self._full_name = full_name
        self._matric_number = matric_number
        self._student_programme = programme
        self._level = level
        
        FUPRE_CHE_Students_200_level.fupre_all_200_level_students.append(self)
        #Actions to execute
    @classmethod
    def instantiate_studentname_id_csv(cls):
        current_folder1 = os.path.dirname(__file__) ## Gets the current file's directory
        file_path1 = os.path.join(current_folder1, "STUDENT CATALOGUE","FUPRE_CHE_200_LEVEL_STUDENTS.csv")
        '''
        In plain English: encoding='utf-8' tells Python how to read/write letters in the file.

        Computers store text as bytes. An encoding is the “alphabet key” that turns those bytes into real characters.

        UTF-8 is the modern, worldwide alphabet key. It understands virtually every character: English, accents (é, ọ, ṣ), the naira sign (₦), emojis, etc.

        Why you should care

        If you don't specify an encoding, Python uses your computer's default (e.g., Windows often uses cp1252). That can make names with accents or Nigerian characters show up as � or cause UnicodeDecodeError
        '''
        with open(file_path1, 'r', newline = '', encoding = 'utf-8') as FC2LS:
            reader = csv.DictReader(FC2LS, skipinitialspace=True)
            student_names_and_id = list(reader)

            for each_student_names_and_id in student_names_and_id:
                # I did this in case my file is huge to process row now and forget it (uses very little memory)
                firstname = (each_student_names_and_id.get('STUDENT FIRST NAME') or '').strip().upper()
                surname = (each_student_names_and_id.get('STUDENT SURNAME') or '').strip().upper()
                matric_number = (each_student_names_and_id.get('STUDENT MATRIC/REGISTRATION NUMBER') or '').strip()
                programme = (each_student_names_and_id.get('PROGRAMME') or '').strip()
                level = (each_student_names_and_id.get('LEVEL') or '').strip()
                if not (firstname and surname and matric_number and programme and level):
                    continue
                full_name = f"{firstname} {surname}"
                cls(full_name, matric_number, programme, level)
        
        return cls.fupre_all_200_level_students
    
    @property
    def student_matricnum(self):
        return self._matric_number
    
    @property
    def student_fullname(self):
        return self._full_name
    
    @property
    def student_level(self):
        return self._level
    
    @property
    def student_programme(self):
        return self._student_programme
    
    @classmethod
    def instantiate_student_200level_course(cls):
        current_folder2 = os.path.dirname(__file__)
        file_path2 = os.path.join(current_folder2,"STUDENT CATALOGUE","FUPRE_COURSE_CATALOGUE_CHE_200_LEVEL.csv")
        if not os.path.exists(file_path2):
            raise FileNotFoundError(f"CSV not found at: {file_path2}")
        with open (file_path2, 'r', newline='', encoding= "utf-8") as F2C:
            student_200level_courses = csv.DictReader(F2C, skipinitialspace=True)

            for each_course1 in student_200level_courses:
                course_title = (each_course1.get("COURSE TITLE") or "").strip().upper()
                course_code = (each_course1.get("COURSE CODE") or "").strip().upper()
                course_level = (each_course1.get("LEVEL") or "").strip()
                course_creditunit = (each_course1.get("CREDITS") or "").strip()
                course_type = (each_course1.get("TYPE") or "").strip()
                if not (course_title and course_code and course_level and course_creditunit and course_type):
                    continue
                course_title_code = f"{course_code} {course_title}"
                try: 
                    credit_unit = int(course_creditunit)
                except ValueError:
                    #skipped malformed cell
                    continue

                cls.fupre_200level_courses[course_title_code] = {   
                    "COURSE CREDIT UNIT":credit_unit,
                    "SCHOOL LEVEL":course_level,
                    "COURSE TYPE":course_type,
                }
            

        return cls.fupre_200level_courses

    @classmethod
    def instantiate_student_100level_course(cls):  
        current_folder3 = os.path.dirname(__file__)
        file_path3 = os.path.join(current_folder3, "STUDENT CATALOGUE","FUPRE_COURSE_CATALOGUE_CHE_100_LEVEL.csv")
        if not os.path.exists(file_path3):
            raise FileNotFoundError(f"CSV not found at: {file_path3}")
        
        with open (file_path3, 'r', newline= '', encoding= 'utf-8') as F1C:
            student_100level_courses = csv.DictReader(F1C, skipinitialspace=True)

            for each_course2 in student_100level_courses:
                course_title = (each_course2.get("COURSE TITLE") or "").strip().upper()
                course_code = (each_course2.get("COURSE CODE") or "").strip().upper()
                course_level = (each_course2.get("LEVEL") or "").strip()
                course_creditunit = (each_course2.get("CREDITS") or "").strip()
                course_type = (each_course2.get("TYPE") or "").strip()
                if not (course_title and course_code and course_level and course_creditunit and course_type):
                    continue
                course_title_code = f"{course_code} {course_title}"
                
                try: 
                    credit_unit = int(course_creditunit)
                except ValueError:
                    #skipped malformed cell
                    continue

                cls.fupre_100level_courses[course_title_code] = {   
                    "COURSE CREDIT UNIT":credit_unit,
                    "SCHOOL LEVEL":course_level,
                    "COURSE TYPE":course_type,
                }
            

        return cls.fupre_100level_courses
    
    @classmethod
    def instantiate_student_200level_electivecourse(cls):
        current_folder4 = os.path.dirname(__file__)
        file_path4 = os.path.join(current_folder4, "STUDENT CATALOGUE", "FUPRE_ELECTIVE_COURSE_CATALOGUE_CHE_200_LEVEL.csv")
        if not os.path.exists(file_path4):
            raise FileNotFoundError(f"CSV not found at: {file_path4}")

        with open (file_path4, 'r', newline= '', encoding= 'utf-8') as F2EC:
           student_200level_elective = csv.DictReader(F2EC, skipinitialspace=True)
           
           for each_elective in student_200level_elective:
                course_title = (each_elective.get("COURSE TITLE") or "").strip().upper()
                course_code = (each_elective.get("COURSE CODE") or "").strip().upper()
                course_level = (each_elective.get("LEVEL") or "").strip()
                course_creditunit = (each_elective.get("CREDITS") or "").strip()
                course_type = (each_elective.get("TYPE") or "").strip()
                if not (course_title and course_code and course_level and course_creditunit and course_type):
                    continue

                try:
                    credit_unit = int(course_creditunit)
                except ValueError:
                    continue

                course_code_title = f"{course_code} {course_title}"

                cls.fupre_200levelstudent_elective[course_code_title] = {
                    "COURSE CREDIT UNIT":credit_unit,
                    "SCHOOL LEVEL":course_level,
                    "COURSE TYPE":course_type, 
                }

        return cls.fupre_200levelstudent_elective

    @classmethod
    def instantiate_grade_scale(cls):
        current_folder5 = os.path.dirname(__file__)
        file_path5 = os.path.join(current_folder5, "STUDENT CATALOGUE", "FUPRE_CGPA_SCALE.csv")

        if not os.path.exists(file_path5):
            raise FileNotFoundError(f"CSV file not found at: {file_path5}")
        
        with open (file_path5, 'r', newline= '', encoding ='utf-8') as FCS:
            student_cgpa_scale = csv.DictReader(FCS, skipinitialspace=True)
            #print("Headers I see:", student_cgpa_scale.fieldnames)

            for each_cgpa_value in student_cgpa_scale:
                score = (each_cgpa_value.get("SCORE") or '').strip()
                letter = (each_cgpa_value.get("LETTER") or '').strip().upper()
                points = (each_cgpa_value.get("POINTS(5.0 max)") or '').strip()
                descriptor = (each_cgpa_value.get("DESCRIPTOR/CLASS") or '').strip()

                if not (score and letter):
                    continue

                # try:
                #     school_points = float(points)
                # except ValueError:
                #     continue

                cls.fupre_CGPA_Scale[letter] = {
                    "Score":score,
                    "Points":points,
                    "Descriptor":descriptor,
                }

        return cls.fupre_CGPA_Scale




    def __str__(self):
        #__str__ is a special (“dunder”) method that tells Python how to turn your object into a human-readable string.
        return f"Name = {self._full_name}, Matric Number = {self._matric_number}, Programme = {self._student_programme}, Level = {self._level}"
    
    def __repr__(self):
        
        return f"Name = {self._full_name}, Matric Number = {self._matric_number}, Programme = {self._student_programme}, Level = {self._level}"

if __name__ == "__main__":


    # Students = FUPRE_CHE_Students_200_level.instantiate_studentname_id_csv()
    #print(FUPRE_CHE_Students_200_level.fupre_all_200_level_students)
    # for each_number, each_student in enumerate(Students, start = 1):
    #     print(f"{each_number}. {each_student} ")
    # FUPRE_CHE_Students_200_level.instantiate_student_200level_course()
    # print(FUPRE_CHE_Students_200_level.fupre_all_200_level_students)

    #CHE_200L_Courses = FUPRE_CHE_Students_200_level.instantiate_student_200level_course()
    # This will bring out a tuple
    # for each_number, each_CHE_200L_course in enumerate(CHE_200L_Courses.items(), start = 1):
    #     print(f"{each_number}. {each_CHE_200L_course}")
    
    # To call 200level courses
    #CHE_200L_Courses = FUPRE_CHE_Students_200_level.instantiate_student_200level_course()
    # for each_number, (each_CHE_200L_course,each_200Lcourseinfo) in enumerate(CHE_200L_Courses.items(), start = 1):
    #     course_level = (each_200Lcourseinfo.get("SCHOOL LEVEL",""))
    #     course_creditunit = (each_200Lcourseinfo.get("COURSE CREDIT UNIT","")) 
    #     course_type = (each_200Lcourseinfo.get("COURSE TYPE","")) 
    #     print(f"{each_number}. {each_CHE_200L_course} - Level:{course_level} - Credit unit:{course_creditunit} - Course type:{course_type}")

    # To call 100level courses
    # CHE_100L_Courses = FUPRE_CHE_Students_200_level.instantiate_student_100level_course()

    # for each_number, (each_CHE_100L_course, each_100Lcourseinfo) in enumerate(CHE_100L_Courses.items(), start= 1):
    #     course_level = (each_100Lcourseinfo.get("SCHOOL LEVEL",""))
    #     course_creditunit = (each_100Lcourseinfo.get("COURSE CREDIT UNIT","")) 
    #     course_type = (each_100Lcourseinfo.get("COURSE TYPE","")) 
    #     print(f"{each_number}. {each_CHE_100L_course} - Level:{course_level} - Credit unit:{course_creditunit} - Course type:{course_type}")


    # # To call 200level electives
    # CHE_200L_elective = FUPRE_CHE_Students_200_level.instantiate_student_200level_electivecourse()

    # for each_number, (each_CHE_200L_elective, each_200L_electiveinfo) in enumerate(CHE_200L_elective.items(), start = 1):
    #     elective_course_level = (each_200L_electiveinfo.get("SCHOOL LEVEL",''))
    #     elective_course_creditunit = (each_200L_electiveinfo.get("COURSE CREDIT UNIT","")) 
    #     elective_course_type = (each_200L_electiveinfo.get("COURSE TYPE","")) 
    #     print(f"{each_number}. {each_CHE_200L_elective} - Level:{elective_course_level} - Credit unit:{elective_course_creditunit} - Course type:{elective_course_type}")

    # To call CGPA SCALE
    uni_cgpa_scale = FUPRE_CHE_Students_200_level.instantiate_grade_scale()
    for each_number, (each_uni_cgpa_scale,each_scale_info) in enumerate(uni_cgpa_scale.items(), start = 1):
        uni_score = (each_scale_info.get("Score",""))
        uni_points = (each_scale_info.get("Points",""))
        uni_descriptor = (each_scale_info.get("Descriptor",""))

        print(f"{each_number}. {each_uni_cgpa_scale} - Score:{uni_score} - Points:{uni_points} - Descriptor:{uni_descriptor}")



