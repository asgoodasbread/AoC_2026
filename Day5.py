import math
import re 

with open('inputs/input_day5.txt', 'r') as f:
    content = f.read()

test_input = '[9] [*9] [/2] [1->9] [oct] [bksp]'

class Buttons:
    def __init__(self, current_state):
        self.current_state = current_state
    
    def Handle_Button(self, command):
        if '->' in command:
            self.Replace(command)
        elif '*' in command:
            self.Multiply(command)
        elif '/' in command:
            self.Divide(command)
        elif 'oct' in command:
            self.Octal()
        elif 'bksp' in command:
            self.Backspace()
        else:
            self.Append(command)
    
    def Append(self, command):
        digit = re.findall(r'\d+', command)
        self.current_state = str(int(self.current_state + digit[0]))
    
    def Multiply(self, command):
        multiplier = re.findall(r'\d+', command)
        self.current_state = str(int(self.current_state) * int(multiplier[0]))
    
    def Divide(self, command):
        divider = re.findall(r'\d+', command)
        self.current_state = str(int(self.current_state) // int(divider[0]))
    
    def Replace(self, command):
        replacement = re.findall(r'\d+', command)
        table = str.maketrans({replacement[0]: replacement[1]})
        self.current_state = str(int(self.current_state.translate(table)))
    
    def Octal(self):
        self.current_state = oct(int(self.current_state))[2:]
    
    def Backspace(self):
        self.current_state = self.current_state[:-1]
        if self.current_state == '':
            self.current_state = '0'
    
    def show_current(self):
        print(self.current_state)

def part_1():
    seen = set('0')
    current = set('0')

    for _ in range(3):
        visited = set()
        for n in current:
            for press in content.split():
                newButtons = Buttons(n)
                newButtons.Handle_Button(press)
                result = newButtons.current_state
                if result not in seen:
                    seen.add(result)
                    visited.add(result)
        current = visited

    print(sum(int(n) for n in seen))

# part_1()

class LimitButton(Buttons):
    def Handle_Button(self, command):
        result = self.current_state
        super().Handle_Button(command)
        if len(self.current_state) > 4:
            self.current_state = result

def part_2():
    seen = set('0')
    current = set('0')
    
    while current:
        visited = set()
        for n in current:
            for press in content.split():
                newButtons = LimitButton(n)
                newButtons.Handle_Button(press)
                result = newButtons.current_state
                if result not in seen:
                    seen.add(result)
                    visited.add(result)
        current = visited
    
    print(sum(int(n) for n in seen))

part_2()