import score_analyzer_function_hammit as functs         #import function file, simplify name to functs to make it simpler

studentsToBeGraded = int(input('How may grades would you like to decipher? '))      #how many times the function from the functions file will repeat

for i in range(0,studentsToBeGraded):       #repeat for amount of times requested
    name = input(f"Please input student #{i+1}'s name. ")
    numGrade = int(input(f"Please input {name}'s number grade. "))      #grade to be turned into a letter
    letGrade = functs.analyzeGrade(numGrade)       #run the function for a letter grade
    studentInfo = functs.returnList(name,numGrade,letGrade)     #run the function for the list
    print(studentInfo)      #print the list