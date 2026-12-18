# University Employee & Payroll System (Inheritance + Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name, self.department, self.base_salary = emp_id, name, department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{type(self).__name__:<20}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100 if self.attendance_pct >= 75 else self.attendance_pct / 200
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee(1, "Dr. Sharma", "CS", 80000, 20, 10, 5000),
        FullTimeEmployee(2, "Prof. Iyer", "Maths", 70000, 20, 10, 3000),
        PartTimeEmployee(3, "Neha", "Physics", 800, 60),
        PartTimeEmployee(4, "Karan", "CS", 750, 45),
        Intern(5, "Aman", "CS", 12000, 90),
        Intern(6, "Pooja", "Library", 10000, 60),
    ]
    print("=" * 70)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<20}{'Salary':>12}")
    print("=" * 70)
    total = 0
    for emp in staff:                         # polymorphic call
        sal = emp.calculate_salary()
        total += sal
        print(emp.display_info() + f"{sal:>12,.2f}")
    print("-" * 70)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<52}{total:>12,.2f}")


if __name__ == "__main__":
    main()
