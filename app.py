from nicegui import ui
from math import sqrt

# Global state
state = {'expression': ""}

def press(num):
    state['expression'] += str(num)
    display.set_value(state['expression'])

def equalpress():
    try:
        # Security note: eval is fine for personal projects, 
        # but be careful with user input in public web apps!
        result = str(eval(state['expression']))
        display.set_value(result)
        state['expression'] = result
    except Exception:
        ui.notify('Invalid Expression', type='negative')
        display.set_value("Error")
        state['expression'] = ""

def clear():
    state['expression'] = ""
    display.set_value("")

def calculate_sqrt():
    try:
        val = eval(state['expression'])
        result = str(sqrt(val))
        display.set_value(result)
        state['expression'] = result
    except Exception:
        ui.notify('Calculation Error', type='negative')

# --- UI STYLING ---
ui.query('body').style('background-color: #121212; font-family: sans-serif;')

with ui.card().classes('fixed-center shadow-lg p-4').style('width: 320px; border-radius: 20px; background-color: #1e1e1e'):
    # Calculator Screen
    display = ui.input(value='0').props('readonly borderless color=white').classes('w-full text-4xl text-right mb-4 q-px-md text-white')
    
    # Button Grid
    with ui.element('div').classes('grid grid-cols-4 gap-3'):
        # row 1
        ui.button('C', on_click=clear).classes('bg-grey-7 text-black font-bold')
        ui.button('√', on_click=calculate_sqrt).classes('bg-grey-7 text-black font-bold')
        ui.button('%', on_click=lambda: press('/100')).classes('bg-grey-7 text-black font-bold')
        ui.button('/', on_click=lambda: press('/')).classes('bg-orange-6 font-bold')

        # row 2, 3, 4 (Numbers)
        btns = [
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+'
        ]
        for b in btns:
            color = 'bg-grey-9' if b.isdigit() else 'bg-orange-6'
            ui.button(b, on_click=lambda x=b: press(x)).classes(f'{color} font-bold rounded-full')

        # row 5
        ui.button('0', on_click=lambda: press('0')).classes('col-span-2 bg-grey-9 font-bold rounded-full')
        ui.button('.', on_click=lambda: press('.')).classes('bg-grey-9 font-bold')
        ui.button('=', on_click=equalpress).classes('bg-orange-6 font-bold')

ui.run(title="Pro Web Calc", port=8080, dark=True)
