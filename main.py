import Student

# Λίστα με όλους τους μαθητές
student_list = []

# Συνάρτηση για την προσθήκη ενός μαθητή στη λίστα
# Το stud θα είναι ένα αντικείμενο της κλάσης Student
def add_student(stud):      # Γιώργος
    for student in student_list:
        if student.id == stud.id:
            return
    student_list.append(stud)

# Συνάρτηση για την αφαίρεση ενός μαθητή από τη λίστα με βάση το ID
def remove_student(id):     # Πέτρος
    for student in student_list:
        if student.id == id:
            student_list.remove(student)
            return

# Υπολογίζει και επιστρέφει τον μέσο όρο ηλικίας όλων των μαθητών
def calculate_average_age():    # Βασίλης
    total_age = sum(student.age for student in student_list)
    return total_age / len(student_list) if student_list else 0

# Εμφανίζει τις πληροφορίες όλων των μαθητών
def display_students():         # Σιμόν
    for student in student_list:
        student.show_info()

# Αυξάνει την ηλικία όλων των μαθητών κατά 1 χρόνο
def increase_age():  
    for student in student_list:
        student.age +=1 # Θοδωρής, OK

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει περάσει (gradeAvg >= 5), αλλιώς επιστρέφει False
def pass_student(id):       # Γιώργος
    for student in student_list:
        if student.id == id:
            return student.gradeAvg >= 5
    return False

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει αποτύχει (gradeAvg < 5), αλλιώς επιστρέφει False
def fail_student(id):       # Πέτρος
    for student in student_list:
        if student.id == id:
            if student.gradeAvg < 5:
                return True
    return False

# Εμφανίζει τις πληροφορίες όλων των μαθητών που έχουν μέσο όρο βαθμολογίας μεγαλύτερο από 8
def show_exceptional_students():    # Βασίλης
    for student in student_list:
        if student.gradeAvg > 8:
            student.show_info()

# Επιστρέφει τον χαμηλότερο βαθμό
def get_min_grade():        # Σιμόν
    if not student_list:
        return None

    min_grade = student_list[0].gradeAvg

    for student in student_list:
        if student.gradeAvg < min_grade:
            min_grade = student.gradeAvg

    return min_grade             

# Επιστρέφει τον Μέσο Όρο Βαθμολογίας όλων των μαθητών
def get_class_average():        # Θοδωρής
    sum_of_people = len(student_list)
    sum_of_grades = 0

    for student in student_list:
        sum_of_grades += student.gradeAvg

    average = sum_of_grades / sum_of_people if sum_of_people > 0 else 0
    return average

# Κυρίως πρόγραμμα που τρέχει το μενού και καλεί τις αντίστοιχες συναρτήσεις
def main():
    while True:
        print("\n--- Student Management ---")
        print("1. Add student")
        print("2. Remove student")
        print("3. Calculate average age")
        print("4. Display students")
        print("5. Increase all students' ages")
        print("6. Check whether a student passed")
        print("7. Check whether a student failed")
        print("8. Show exceptional students")
        print("9. Get minimum grade")
        print("10. Get class average")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            grade_avg = float(input("Grade average: "))
            add_student(Student.Student(student_id, name, age, grade_avg))
        elif choice == "2":
            remove_student(input("Student ID: "))
        elif choice == "3":
            print(calculate_average_age())
        elif choice == "4":
            display_students()
        elif choice == "5":
            increase_age()
        elif choice == "6":
            print(pass_student(input("Student ID: ")))
        elif choice == "7":
            print(fail_student(input("Student ID: ")))
        elif choice == "8":
            show_exceptional_students()
        elif choice == "9":
            print(get_min_grade())
        elif choice == "10":
            print(get_class_average())
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
    