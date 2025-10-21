import csv
import os
import random
from Student_initialization import FUPRE_CHE_Students_200_level

class Enrollment_system(FUPRE_CHE_Students_200_level):
    _max_electives = 4
    _max_sum_cu_electives = 10
    _max_cu_carryovers = 6
    
    
    student_course_enrollment = {}
    
    def __init__(self, full_name, matric_number, programme, level,enrollment = None):
        super().__init__(full_name, matric_number, programme, level)
        self.enrollment = enrollment or {
            "CHE_200Level_corecourses": set(), 
            "CHE_200L_electivecourses": set(), 
            "CHE_student_carryovers": set(),
            "Scores":{},
            "Grades":{},
            }
        #Enrollment_system.student_course_enrollment.append(self)

    @classmethod
    def call_CHE200L_data(cls):
        cls.instantiate_studentname_id_csv()
        cls.instantiate_student_200level_course()
        cls.instantiate_student_200level_electivecourse()
        cls.instantiate_student_100level_course()

    def enroll_core_course(self):
        CHE_200L_corecourses = self.__class__.fupre_200level_courses
        student_core_courses = self.enrollment["CHE_200Level_corecourses"]
        for each_corecourse_code in CHE_200L_corecourses:
            student_core_courses.add(each_corecourse_code)

    def enroll_elective_course(self):
        CHE_200L_electivecourses = self.__class__.fupre_200levelstudent_elective.items()
        student_electivecourse = self.enrollment["CHE_200L_electivecourses"]
        
        #Tiny reminder not to start total_elective_creditunit from 0
        elective_coursecsv = self.__class__.fupre_200levelstudent_elective 
        total_elective_creditunit = sum(elective_coursecsv[each_elective]["COURSE CREDIT UNIT"] for each_elective in student_electivecourse)
        for each_elective_key,each_elective_value in CHE_200L_electivecourses:
            selected_electives = len(student_electivecourse)
            creditunit = each_elective_value.get("COURSE CREDIT UNIT")
            
            if each_elective_key in student_electivecourse:
                continue

            elif (total_elective_creditunit + creditunit) <= self._max_sum_cu_electives and selected_electives < self._max_electives:
                student_electivecourse.add(each_elective_key)
                total_elective_creditunit += creditunit

            elif (total_elective_creditunit + creditunit) > self._max_sum_cu_electives or selected_electives >= self._max_electives:
                continue
            
            
            #print("You can't register more than 4 electives and Do not exceed total credit unit.")


        
        new_selected_electives = len(student_electivecourse)
        if (total_elective_creditunit) == self._max_sum_cu_electives and new_selected_electives == self._max_electives:
            print("Elective registration is complete.")

        elif (total_elective_creditunit) < self._max_sum_cu_electives or new_selected_electives < self._max_electives:
            print("Select more electives to reach exactly 4 courses and 10 credits..")
    
    def enroll_carryover_courses(self):
        CHE_100L_carryovercourses = self.__class__.fupre_100level_courses.items()
        student_carryovercourse = self.enrollment["CHE_student_carryovers"]
          
        #Tiny reminder not to start total_elective_creditunit from 0
        carryover_coursecsv = self.__class__.fupre_100level_courses 
        total_carryover_cu = sum(carryover_coursecsv[each_carryover]["COURSE CREDIT UNIT"] for each_carryover in student_carryovercourse)
        for each_carryover_key,each_carryover_value in CHE_100L_carryovercourses:
            creditunit = each_carryover_value.get("COURSE CREDIT UNIT")
            
            if each_carryover_key in student_carryovercourse:
                continue

            elif (total_carryover_cu + creditunit) <= self._max_cu_carryovers:
                student_carryovercourse.add(each_carryover_key)
                total_carryover_creditunit += creditunit

            elif (total_carryover_cu + creditunit) > self._max_cu_carryovers:
                continue
 
        if (total_carryover_cu) == self._max_cu_carryovers:
            print("Your carry-over registration is complete.")
            

        elif (total_carryover_cu) < self._max_cu_carryovers:
            print("Select more carry-overs to reach exactly 6 credits.")

    @classmethod
    def show_student_enrolled_course(cls):
        CHE200L_student_matricno = input("Please Enter your matriculation number: ").strip().upper()
        CHE200L_student_name = input("Please Enter your name: ").strip().upper()
        CHE200L_student_level = input("Please Enter your level: ").strip()
        FUPRECHE_200L_Students = cls.fupre_all_200_level_students
        found = None
        
        for each_student in FUPRECHE_200L_Students:
            if each_student.student_matricnum == CHE200L_student_matricno and each_student.student_fullname.upper() == CHE200L_student_name and each_student.student_level == CHE200L_student_level:
                print(f"Found: {each_student.student_matricnum}-{each_student.student_fullname.upper()} in {each_student.student_level}Level, your core courses are:")
                found = each_student
                break

        if not found:
                print(f"Student not found: {CHE200L_student_name}-{CHE200L_student_matricno} ")

                return
        else:
            found.enroll_core_course()
            selected_corecourses = found.enrollment["CHE_200Level_corecourses"]
            corecourse_csv = cls.fupre_200level_courses
        
            for each_number,each_course in enumerate(sorted(selected_corecourses), start = 1):
                    info = corecourse_csv.get(each_course,{})
                    course_type = info.get("COURSE TYPE","")
                    core_cu = info.get("COURSE CREDIT UNIT",0) 
                    print(f"\n{each_number}. {each_course} - {core_cu} Credit unit - {course_type}")


        #To add electives
        while True:
            choice = input("\nType 'M' to manually input your choice electives or 'A' for it to be automatically selected for you:").strip().upper()
            selected_electivecourses = found.enrollment["CHE_200L_electivecourses"]
            elective_csv = cls.fupre_200levelstudent_elective
            if choice == "M":
                total_electcu = sum(elective_csv[each_elective]["COURSE CREDIT UNIT"] for each_elective in selected_electivecourses)
        
                while len(selected_electivecourses) < cls._max_electives and total_electcu < cls._max_sum_cu_electives:
                    choice_elect = input("Please type in your electives like so 'Course Code' 'Course Name':").strip().upper()
                    if choice_elect in selected_electivecourses:
                        print("You already selected that elective.")
                        continue

                    if choice_elect not in elective_csv:
                        print("That course code/title does not exist."); 
                        continue

                    count_elect_cu = int(elective_csv[choice_elect]["COURSE CREDIT UNIT"])
                    #Feasibility check
                    new_total_cu = total_electcu + count_elect_cu
                    new_whatif_count = len(selected_electivecourses) + 1
                    elect_slots_left = cls._max_electives - new_whatif_count
                    elect_credit_needed = cls._max_sum_cu_electives - new_total_cu

                    min_elect_possible = 2 * elect_slots_left
                    max_elect_possible  = 3 * elect_slots_left

                    if not (min_elect_possible <= elect_credit_needed <= max_elect_possible):
                        print("If we add this, you cannot reach exactly 10 credits with the remaining slots.")
                        
                        continue

                    if len(selected_electivecourses) >= cls._max_electives or (count_elect_cu + total_electcu) > cls._max_sum_cu_electives:
                        print(f"That choice would exceed the limits (max 4 electives, max 10 credits).")

                        decision = input("Type 'M' for yes manually or 'A' for yes automatically if you want to proceed: ").strip().upper() 
                        while True:
                            if decision == "A":
                                auto_removed_elective = max(selected_electivecourses, key = lambda k:int(elective_csv[k]["COURSE CREDIT UNIT"]))
                                selected_electivecourses.remove(auto_removed_elective)
                                total_electcu -= int(elective_csv[auto_removed_elective]["COURSE CREDIT UNIT"])
                                print(f"{CHE200L_student_matricno}-{CHE200L_student_level}, you removed {auto_removed_elective}. You are now at {total_electcu}")

                            if len(selected_electivecourses) < cls._max_electives and (count_elect_cu + total_electcu) <= cls._max_sum_cu_electives:
                                selected_electivecourses.add(choice_elect)
                                total_electcu += count_elect_cu
                                break

                            elif decision == "M":
                                if not selected_electivecourses:
                                    print("You have no electives to remove")
                                print("Your current electives are: ")

                                for each_number, each_elective in enumerate(sorted(selected_electivecourses), 1):
                                    info = elective_csv.get(each_elective,{})
                                    elect_cu = info.get("COURSE CREDIT UNIT",0)
                                    elect_type = info.get("COURSE TYPE","")
                                    print(f"{each_number}. {each_elective} - {elect_cu} Credit Unit, {elect_type}")

                                manually_removed_elective = input("Type the exact 'CODE - TITLE' of the elective to remove: ").strip().upper()
                                if manually_removed_elective in selected_electivecourses:
                                    selected_electivecourses.remove(manually_removed_elective)
                                    total_electcu -= int(elective_csv[manually_removed_elective]["COURSE CREDIT UNIT"])
                                    print(f"{CHE200L_student_matricno}-{CHE200L_student_level}, you removed {manually_removed_elective}. You are now at {total_electcu}")

                                    if len(selected_electivecourses) < cls._max_electives and (count_elect_cu + total_electcu) <= cls._max_sum_cu_electives:
                                        selected_electivecourses.add(choice_elect)
                                        total_electcu += count_elect_cu
                                        break

                                    else:
                                        print("Still doesn't fit; pick a different elective.")
                                continue

                            else:
                                print("Please type the supposed letter")
                                decision = input("A or M: ").strip().upper()
                                continue

                        continue

                    selected_electivecourses.add(choice_elect)
                    total_electcu += count_elect_cu
                    continue                    
                    # Optional: remind them what they’ve already chosen
                for each_number, each_elective in enumerate(sorted(selected_electivecourses), 1):
                    info = elective_csv.get(each_elective, {})
                    elect_cu = info.get("COURSE CREDIT UNIT",0)
                    elect_type = info.get("COURSE TYPE","")
                    print("Your Electives are: ")
                    print(f"{each_number}. {each_elective} - {elect_cu} Credit Unit, {elect_type}")
                break

            elif choice == "A":
                shuffle_elective = list(cls.fupre_200levelstudent_elective.items())
                random.shuffle(shuffle_elective)
                # original_elective_cs for safe keep
                original_elective_cs = cls.fupre_200levelstudent_elective
                try:
                    #Temporarily replacing the cls.fupre_200levelstudent_elective as a variable for the 
                    #shuffled elective
                    cls.fupre_200levelstudent_elective = dict(shuffle_elective)

                    #auto-picking my existing method
                    found.enroll_elective_course()
                
                finally:
                    #Restoring the original cls.fupre_200levelstudent_elective 
                    cls.fupre_200levelstudent_elective = original_elective_cs

                student_selected_elective = found.enrollment["CHE_200L_electivecourses"]
                if not student_selected_elective:
                    print("No data in the students database")

                else:
                    elective_csv = cls.fupre_200levelstudent_elective
                    for each_number,each_elective in enumerate(sorted(student_selected_elective), start=1):
                        info2 = elective_csv.get(each_elective,{})
                        elect_cu = info2.get("COURSE CREDIT UNIT",0)
                        elect_type = info2.get("COURSE TYPE","")
                            
                        print(f"\n{each_number}. {each_elective} - {elect_cu} Credit unit - {elect_type}")
                break

            else:
                print("Please type the suppose letter")
                                   
        #To add carry-overs
        while True:
            choice = input("\nDo you have a carry-over, if 'YES' type 'Y' if 'NO' type 'N': ").strip().upper()
            
            if choice == "N":
                print("\nNo 100-level course selected.")
                break

            if choice != "Y":
                print("\nPlease type 'Y' or 'N'.")
                continue

            if choice == "Y":
                selected_carryovercourses = found.enrollment["CHE_student_carryovers"]
                carryover_csv = cls.fupre_100level_courses
                total_carryovercu = sum(carryover_csv[each_carryover]["COURSE CREDIT UNIT"] for each_carryover in selected_carryovercourses)
        
                while total_carryovercu < cls._max_cu_carryovers:
                    choice_carryover = input("Please type in your 100 level course like so 'Course Code' 'Course Name'(or type DONE to finish):").strip().upper()
                    
                    if choice_carryover == "DONE":
                        break
                    
                    if choice_carryover in selected_carryovercourses:
                        print(f"The course - {choice_carryover} has been already selected by you.")
                        continue

                    if choice_carryover not in carryover_csv:
                        print(f"The course- {choice_carryover} code/title does not exist in the database.") 
                        continue

                    count_carryover_cu = int(carryover_csv[choice_carryover]["COURSE CREDIT UNIT"])

                    if  (count_carryover_cu + total_carryovercu) > cls._max_cu_carryovers:
                        print(f"That choice would exceed the limits (max 6 credits).")

                        # Let the student remove something to make space
                        while True:
                            if not selected_carryovercourses:
                                print("You have no 100 level course to remove")
                                break

                            print("Your current 100 level courses are: ")

                            for each_number, each_carryover in enumerate(sorted(selected_carryovercourses), 1):
                                info = carryover_csv.get(each_carryover,{})
                                carryover_cu = info.get("COURSE CREDIT UNIT",0)
                                carryover_type = info.get("COURSE TYPE","")
                                print(f"{each_number}. {each_carryover} - {carryover_cu} Credit Unit, {carryover_type}")

                            manually_removed_carryover = input("\nType the exact 'CODE - TITLE' of the 100level course to remove: ").strip().upper()
                            if manually_removed_carryover in selected_carryovercourses:
                                selected_carryovercourses.remove(manually_removed_carryover)
                                total_carryovercu -= int(carryover_csv[manually_removed_carryover]["COURSE CREDIT UNIT"])
                                print(f"{CHE200L_student_matricno}-{CHE200L_student_name}, you removed {manually_removed_carryover}. You are now at {count_carryover_cu} credit units")

                                if (count_carryover_cu + total_carryovercu) <= cls._max_cu_carryovers:
                                    selected_carryovercourses.add(choice_carryover)
                                    total_carryovercu += count_carryover_cu
                                    break

                                else:
                                    print("Still doesn't fit; pick a different 100 level course.")
                            
                            else:
                                print("That course is not in your current selections.")

                        continue
            
                    selected_carryovercourses.add(choice_carryover)
                    total_carryovercu += count_carryover_cu
                    continue  
                              
                    # Optional: remind them what they’ve already chosen
                print("\nYour 100-level courses are: ")
                if selected_carryovercourses:
                    for each_number, each_carryover in enumerate(sorted(selected_carryovercourses), 1):
                        info = carryover_csv.get(each_carryover,{})
                        carryover_cu = info.get("COURSE CREDIT UNIT",0)
                        carryover_type = info.get("COURSE TYPE","")
                        print(f"{each_number}. {each_carryover} - {carryover_cu} Credit Unit, {carryover_type}")
                    print(f"You uploaded a total of {len(selected_carryovercourses)} 100-level courses with "
                         f"{total_carryovercu} credit units")
                
                else:
                    print("None")
                break

        #credit units in integer form
        core_cu_map = {
            each_code: int(cls.fupre_200level_courses.get(each_code,{}).get("COURSE CREDIT UNIT",0)) 
                           for each_code in (sorted(found.enrollment["CHE_200Level_corecourses"]))
        }

        elective_cu_map = {
            each_elective: int(cls.fupre_200levelstudent_elective.get(each_elective,{}).get("COURSE CREDIT UNIT",0))
                            for each_elective in (sorted(found.enrollment["CHE_200L_electivecourses"]))
        }

        carryover_cu_map = {
            each_carryover: int(cls.fupre_100level_courses.get(each_carryover,{}).get("COURSE CREDIT UNIT",0))
                                   for each_carryover in (sorted(found.enrollment["CHE_student_carryovers"]))
        }

        core_courses = found.enrollment["CHE_200Level_corecourses"]
        elective_courses = found.enrollment["CHE_200L_electivecourses"]
        carryover_courses = found.enrollment["CHE_student_carryovers"]

        total_electcu = sum(elective_cu_map.values())
        total_carryovercu = sum(carryover_cu_map.values())

        row = {
            "Matric Number": found.student_matricnum,
            "Student Name": found.student_fullname,
            "School Level": found.student_level,
            "Student Programme":found.student_programme,
            "Core Courses": sorted(core_courses),
            "Core Credit-unit": core_cu_map,
            "Elective Courses": sorted(elective_courses),
            "Elective Credit-unit": elective_cu_map,
            "Total Elective Credit-unit": total_electcu,
            "Carry-over Courses": sorted(carryover_courses),
            "Carry-over Credit-unit": carryover_cu_map,
            "Total Carry-over Credit-unit": total_carryovercu,
            
        }

        cls.student_course_enrollment[found.student_matricnum] = row

        return row
    
    @classmethod
    def export_student_course_enrollment_csv(cls):
        file_path = os.path.dirname(__file__)
        current_folder = os.path.join(file_path, "STUDENT CATALOGUE")
        os.makedirs(current_folder, exist_ok=True)
        file_path2 = os.path.join(current_folder,"STUDENTS ENROLLED.csv")

        column_names = ["Matric Number","Student Name","School Level","Student Programme",
                        "Core Courses","Core Credit-unit","Elective Courses","Elective Credit-unit",
                        "Total Elective Credit-unit","Carry-over Courses","Carry-over Credit-unit",
                        "Total Carry-over Credit-unit",
        ]
       
        with open (file_path2, "w", newline="", encoding= "utf-8") as file:
            enrolled_students = csv.DictWriter(file, fieldnames= column_names)
            enrolled_students.writeheader()

            for each_row in cls.student_course_enrollment.values():
                enrolled_students.writerow(each_row)



if __name__ == "__main__":

    Enrollment_system.call_CHE200L_data()
    Enrollment_system.show_student_enrolled_course()
    Enrollment_system.export_student_course_enrollment_csv()
    






        


