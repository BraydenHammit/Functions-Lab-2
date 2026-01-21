def analyzeGrade(numGrade):     #define the function to be used in main code, with the number grade as a parameter

    if numGrade >= 90:     #if grade is at least a 90, return an A
        return 'A'
    elif numGrade >= 80:       #if grade isn't at least a 90, but is at least an 80, return a B
        return 'B'
    elif numGrade >= 70:       #if grade is not at least a 90, isn't at least an 80, but is at least 70, return a C
        return ' C'
    elif numGrade < 70:       #if none of the above statements are true and you have below a 70 (which you should) and return an F
        return 'F'
    

def returnList(name,num,let):       #define function to be used in main file, woth 3 parameters used to return a list

    return [name,num,let]       #return the list