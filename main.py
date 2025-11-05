class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @full_name.setter
    def full_name(self, value):
        first, last = value.split(" ", 1)
        self.first_name = first
        self.last_name = last


p = Person("Ali", "Valiyev")
print(p.full_name)
p.full_name = "Hasan Karimov"
print(p.first_name, p.last_name)
