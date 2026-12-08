import Student

# Λίστα με όλους τους μαθητές
student_list = []

# Συνάρτηση για την προσθήκη ενός μαθητή στη λίστα
# Το stud θα είναι ένα αντικείμενο της κλάσης Student
def add_student(stud):      # Γιώργος
    pass

# Συνάρτηση για την αφαίρεση ενός μαθητή από τη λίστα με βάση το ID
def remove_student(id):     # Πέτρος
    pass

# Υπολογίζει και επιστρέφει τον μέσο όρο ηλικίας όλων των μαθητών
def calculate_average_age():    # Βασίλης
    pass

# Εμφανίζει τις πληροφορίες όλων των μαθητών
def display_students():         # Σιμόν
    for student in student_list:
        student.show_info()

# Αυξάνει την ηλικία όλων των μαθητών κατά 1 χρόνο
def increase_age():         # Θοδωρής
    pass

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει περάσει (gradeAvg >= 5), αλλιώς επιστρέφει False
def pass_student(id):       # Γιώργος
    pass

# Επιστρέφει True αν ο μαθητής με το συγκεκριμένο ID έχει αποτύχει (gradeAvg < 5), αλλιώς επιστρέφει False
def fail_student(id):       # Πέτρος
    pass

# Εμφανίζει τις πληροφορίες όλων των μαθητών που έχουν μέσο όρο βαθμολογίας μεγαλύτερο από 8
def show_exceptional_students():    # Βασίλης
    pass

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
    pass