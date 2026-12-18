# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"[{self.emp_id}] {self.name} ({self.department}) -> Rs. {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav Sharma", "CSE", 50000, 10000, 5000, 8000),
    FullTimeEmployee("E102", "Priya Verma", "ECE", 48000, 9600, 4800, 6000),
    PartTimeEmployee("E201", "Rohan Das", "Math", 800, 40),
    Intern("E301", "Naman Kumar", "AI & ML", 15000, 0.95),
]

print("--- Monthly Polymorphic Payroll Report ---")
total = 0
for emp in employees:
    print(emp.display_info())
    total += emp.calculate_salary()

print(f"\nTotal Monthly Payroll Expenditure: Rs. {total:.2f}")
