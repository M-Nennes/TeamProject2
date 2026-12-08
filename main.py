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
    pass

# Αυξάνει την ηλικία όλων των μαθητών κατά 1 χρόνο
def increase_age():  
    for student in student_list:
        student.age +=1 # Θοδωρής, OK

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
    pass

# Επιστρέφει τον Μέσο Όρο Βαθμολογίας όλων των μαθητών
def get_class_average():        # Θοδωρής
    sum_of_people = 0
    class_average = 0
    for student in student_list:
        sum_of_people += student.gradeAvg

    class_average = sum_of_people / len(student_list)
    return class_average

    