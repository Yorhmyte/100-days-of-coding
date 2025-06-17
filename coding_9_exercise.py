student_scores = {
    "Harry": 81,
    "Ron": 78,
    "Hermione": 99,
    "Draco": 74,
    "Neville": 62,
}

#create an empty dictionary called student score
#student_grades = {}
#for student  in student_scores:
#    score = student_scores[student]
#    if score > 90:
#        student_grades[student] = "Outstanding"
#        
#    elif score > 80:
#        student_grades[student] = "Exceed Expection"
#    elif score > 70:
#        student_grades[student] = "Acceptable"
#    else:
#        student_grades[student] = "Fail"
#print(student_grades)

#Nesting a Dictionary in a Dictionary
#travel_log = {
#    "France": {"cities_visited": ["Paris","Lyon", "Lile"], "total_visits": 12},
#    "Germany": {"cities_visited": ["Berlin", "Munich", "Stutgart"], "total_visits": 8},
#}
#print(travel_log)

#Nesting a Dictionary in a List
#travel_log = [
#    {
#    "country": "France",
#    "cities_visited": ["Paris","Lyon", "Lile"], 
#    "total_visits": 12},
#    {
#    "country": "Germany",
#    "cities_visited": ["Berlin", "Munich", "Stutgart"], 
#    "total_visits": 8,
#    }
#]
#print(travel_log)

travel_log = [
    {
    "country": "France",
    "cities_visited": ["Paris","Lyon", "Lile"], 
    "total_visits": 12},
    {
    "country": "Germany",
    "cities_visited": ["Berlin", "Munich", "Stutgart"], 
    "total_visits": 8,
    }
]

def add_new_country(country_visited, times_visited, cities_visited):
    new_country = {}
    new_country["country"] = country_visited
    new_country["visits"] = times_visited
    new_country["cities_visited"] = cities_visited
    travel_log.append(new_country)
add_new_country("Russia", 2, "Moscow")
print(travel_log)

