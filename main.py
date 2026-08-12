# Seatwork 1 Variables
from pyscript import display, document


name = 'Elianna Co' # string
age = 15 # integer
height1 = 153 # integer
countries_visit = ['France', 'Italy', 'United Kingdom'] # list
student_type = False # boolean
dict_sample = {'color':'red', 'car_brand':'BMW', 'shoe_size':'6', 'best_friend':'Mina'} # dictionary
fav_fruits = {'mango', 'apple', 'grape', 'banana', 'orange'} # set
days_week = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday') # tuple

display(f'Hi! My name is {name}, I am {age} years old and I am {height1} cm tall. Countries I want to visit: {countries_visit}', target='result1')

document.getElementById('result1').innerHTML = f'<span style="text-align: center;"><h2>Hi! My name is <i>{name}</i>. I am {age} years old and I am {height1} cm tall.</h2></span> <span style="color:black;"><ul><li><b>Countries I want to visit:</b> {countries_visit}</li><li><b>Student type:</b> {student_type}</li><li><b>Other info:</b> {dict_sample}</li><li><b>Favorite fruits:</b> {fav_fruits}</li><li><b>Days of the week:</b> {days_week}</li></ul></span>'
