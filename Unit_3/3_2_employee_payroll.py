"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 3 - Object-Oriented Programming in Python
Question Number: 3.2 - University Employee & Payroll System
"""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = str(emp_id)
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)
        if self.base_salary < 0:
            raise ValueError("Base salary cannot be negative.")

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<18} {self.department:<16} ₹{self.calculate_salary():>10,.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = float(hra_percent)
        self.da_percent = float(da_percent)
        self.bonus = float(bonus)

    def calculate_salary(self):
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, fixed_stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.fixed_stipend = float(fixed_stipend)
        self.attendance_factor = float(attendance_factor)
        if not 0 <= self.attendance_factor <= 1:
            raise ValueError("Attendance factor must be between 0 and 1.")

    def calculate_salary(self):
        return self.fixed_stipend * self.attendance_factor


def sample_employees():
    return [
        FullTimeEmployee("E101", "Ananya Sharma", "Computer Science", 50000, 20, 10, 5000),
        FullTimeEmployee("E102", "Rahul Verma", "Administration", 42000, 18, 8, 3000),
        PartTimeEmployee("P201", "Meera Das", "Library", 400, 60),
        PartTimeEmployee("P202", "Kabir Jain", "Laboratory", 350, 72),
        Intern("I301", "Ishita Rao", "AI Research", 12000, 0.95),
        Intern("I302", "Dev Patel", "IT Support", 10000, 0.80),
    ]


def print_payroll(employees):
    print("\nMONTHLY UNIVERSITY PAYROLL")
    print("-" * 75)
    print(f"{'Employee ID':<8} {'Name':<18} {'Department':<16} {'Net Salary':>14}")
    print("-" * 75)
    total = 0.0
    for employee in employees:
        salary = employee.calculate_salary()
        total += salary
        print(employee.display_info())
    print("-" * 75)
    print(f"Total monthly expenditure: ₹{total:,.2f}")


def main():
    employees = sample_employees()
    print_payroll(employees)
    print("\nEmployee details:")
    for employee in employees:
        print(employee.display_info())


if __name__ == "__main__":
    main()
