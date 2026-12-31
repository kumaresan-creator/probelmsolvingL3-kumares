def highest_salary(name, salary):
    max_sal = salary[0]
    max_name = name[0]

    for i in range(0, len(salary), 1):
        if salary[i] > max_sal:
            max_sal = salary[i]
            max_name = name[i]

    return max_name, max_sal


name = ["Arun", "Priya", "Rahul", "Sneha", "Anisha"]
salary = [25000, 45000, 30000, 50000, 100000]

emp_name, emp_sal = highest_salary(name, salary)
print(emp_sal)
print(emp_name)
