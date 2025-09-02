class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.rest_days = rest_days
        self.hours = hours
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours == None:
            hours = (7 - rest_days) * 8
            return cls(name, hours, rest_days, email)
        else:
            return cls(name, hours, rest_days, email)
        
    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email == None:
            email = f"{name}@email.com"
            return cls(name, hours, rest_days, email)
        else:
            return cls(name, hours, rest_days, email)
        
    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        cls.hourly_payment = new_hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment
    
employee = EmployeeSalary.get_hours("Kati", None, 2, None)
employee = EmployeeSalary.get_email(employee.name, employee.hours, employee.rest_days, employee.email)
EmployeeSalary.set_hourly_payment(200)
print(employee.name, employee.hours, employee.rest_days, employee.email)
print(employee.salary())

employee2 = EmployeeSalary.get_hours("Katu", 28, 1, "katu@email.com")
employee2 = EmployeeSalary.get_email(employee2.name, employee2.hours, employee2.rest_days, employee2.email)
EmployeeSalary.set_hourly_payment(10)
print(employee2.name, employee2.hours, employee2.rest_days, employee2.email)
print(employee2.salary())