# if-elif-else statement
from pyscript import display, document


def students_classification(e):
    document.getElementById('result').innerHTML = ''

    classification = document.getElementById('number1').value

    if '100' >classification >= '95':
        display(f'Bergamo 1', target ='result')
    elif '91'<= classification < '95':
        display(f'Bergamo 2', target ='result')
    elif '86' <= classification < '91':
        display(f'Bergamo 3', target ='result')
    elif '75' <= classification < '86':
        display(f'Perugia 1', target ='result')
    elif '65' <= classification < '75':
        display(f'Perugia 2', target ='result')
    else:
        display(f'invalid input', target ='result')
