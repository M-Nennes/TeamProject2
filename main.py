import Student

# Λίστα με όλους τους μαθητές
student_list = []

# Συνάρτηση για την προσθήκη ενός μαθητή στη λίστα
# Το stud θα είναι ένα αντικείμενο της κλάσης Student
def add_student(stud):      # Γιώργος
    pass

# Συνάρτηση για την αφαίρεση ενός μαθητή από τη λίστα με βάση το ID
def remove_student(id):     # Πέτρος
    for student in student_list:
        if student.id == id:
            student_list.remove(student)
            return

# Υπολογίζει και επιστρέφει τον μέσο όρο ηλικίας όλων των μαθητών
def calculate_average_age():    # Βασίλης
    total_age = sum(student.age for student in student_list)
    return total_age / len(student_list) 

# Εμφανίζει τις πληροφορίες όλων των μαθητών
def display_students():         # Σιμόν
    pass

# Αυξάνει την ηλικία όλων των μαθητών κατά 1 χρόνο
def increase_age():         # Θοδωρής
    pass

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει περάσει (gradeAvg >= 5), αλλιώς επιστρέφει False
def pass_student(id):       # Γιώργος
    pass

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει αποτύχει (gradeAvg < 5), αλλιώς επιστρέφει False
def fail_student(id):       # Πέτρος
    for student in student_list:
        if student.id == id:
            if student.gradeAvg < 5:
                return True
    return False

# Εμφανίζει τις πληροφορίες όλων των μαθητών που έχουν μέσο όρο βαθμολογίας μεγαλύτερο από 8
def show_exceptional_students():    # Βασίλης
    for students in student_list:
        if students.gradeAvg > 8:
            students.show_info()

# Επιστρέφει τον χαμηλότερο βαθμό
def get_min_grade():        # Σιμόν
    pass

# Επιστρέφει τον Μέσο Όρο Βαθμολογίας όλων των μαθητών
def get_class_average():        # Θοδωρής
    pass