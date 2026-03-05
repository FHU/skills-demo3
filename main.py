print('I am a bot')

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say_hello(self):
        print(f'Hello, my name is {self.name}, and I am {self.age} years old.')

    class Student:
        def __init__(self, name, age, major):
            super().__init__(name, age)
            self.major = major
    
        def say_hello(self):
            print(f'Hello, my name is {self.name}, I am {self.age} years old, and my major is {self.major}.')
            
person1 = Person('Ian', 19, 'Computer Engineering')
person1.say_hello()
