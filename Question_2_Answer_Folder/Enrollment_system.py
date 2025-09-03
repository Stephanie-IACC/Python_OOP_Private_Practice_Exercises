import csv
import os
from .Student_initialization import FUPRE_CHE_Students_200_level

class Enrollment_system(FUPRE_CHE_Students_200_level):
    _max_electives = 4
    _max_sum_cu_eletives = 10
    _max_carryovers = 6
    student_course_enrollment = []
    
    def __init__(self, full_name, matric_number, programme, level, enrollment):
        super().__init__(full_name, matric_number, programme, level)

        self.enrollment = enrollment or {
            "CHE_200Level_corecourses": set(), 
            "CHE_200Level_electives": set(), 
            "CHE_student_carryovers": set()
            }

        Enrollment_system.student_course_enrollment.append(self)

    def enroll_core_course(self):
        CHE_200L_corecourses = self.__class__.fupre_200level_courses
        student_core_courses = self.enrollment["CHE_200Level_corecourses"]
        for each_corecourse_code in CHE_200L_corecourses:
            student_core_courses.add(each_corecourse_code)

    # def enroll_elective_course(self):
    #     CHE_200L_electives = self.__class__.fupre_200levelstudent_elective
    #     student_chosen_electives = self.enrollment["CHE_200Level_electives"]
    #     for each_elective_code in CHE_200L_electives:
    #         student_chosen_electives.add(each_elective_code)
        
    #     #adding core electives with rules
    #     while True:
    #         for each_electives in student_chosen_electives:
    #             if each_electives in CHE_200L_electives:





        # #total credit unit for electives already chosen
        # total_credit_unit = 0
        # for each_chosen_electives in student_chosen_electives:
        #     if each_chosen_electives in CHE_200L_electives:
        #         try:
        #             total_credit_unit += int(CHE_200L_electives[each_chosen_electives]["COURSE CREDIT UNIT"])
        #         except(KeyError,ValueError,TypeError):
        #             pass

        #  # 2) iterate available electives and add while respecting both limits:
        # #    - number of electives <= _max_electives
        # #    - sum of CUs <= _max_sum_cu_eletives   
        # for each_elective_key, each_elective_info in CHE_200L_electives.items():    
        #     # skip if already chosen
        #     if each_elective_key in student_chosen_electives:
        #         continue

        #     # respect the count limit
        #     if len(student_chosen_electives) >= self._max_electives:
        #         break  # stop adding more electives

        #     # check CU cap
        #     try:
        #         credit_unit = int(each_elective_info.get("COURSE CREDIT UNIT", 0))
        #     except (ValueError, TypeError):
        #         continue

        #     if total_credit_unit + credit_unit > self._max_sum_cu_eletives:
        #         continue  # would exceed 10 CU, try next elective

        #     # add it
        #     student_chosen_electives.add(each_elective_key)
        #     total_credit_unit += credit_unit
            
            


c = Enrollment_system.enroll_core_course
print(c)
        




        


