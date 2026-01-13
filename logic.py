def assign_school(age : int) -> str:
    # Ineligible
    if age< 3:
        return "INELIGIBLE"
    
    # Primary School
    elif 3 <= age < 10:
        return "PRIMARY SCHOOL"
        
    # Secondary School
    elif  10 <= age < 17:
        return "SECONDARY SCHOOL"
        
    # Adult Education
    else:
        return "ADULT"