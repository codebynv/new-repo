"""Inheritance, super(), property validation, and polymorphic payroll.

Level: Intermediate
Author: Nirav Vala

Sample Output:
    Nirav Vala (Salaried): $6000.00
    Asha (Hourly): $3400.00
    Total monthly payroll: $9400.00
"""


class Employee:
    """Base employee class holding common identity attributes."""

    def __init__(self, name: str, employee_id: str) -> None:
        if not name.strip() or not employee_id.strip():
            raise ValueError("name and employee_id cannot be empty")
        self.name = name.strip()
        self.employee_id = employee_id.strip()

    def monthly_pay(self) -> float:
        """Calculate monthly compensation (overridden by subclasses)."""
        raise NotImplementedError("Subclasses must implement monthly_pay()")

    def summary(self) -> str:
        """Return formatted compensation summary."""
        return f"{self.name} [{self.employee_id}]: ${self.monthly_pay():.2f}"


class SalariedEmployee(Employee):
    """Full-time employee paid a fixed annual salary."""

    def __init__(self, name: str, employee_id: str, annual_salary: float) -> None:
        super().__init__(name, employee_id)
        if annual_salary < 0:
            raise ValueError("annual_salary cannot be negative")
        self._annual_salary = float(annual_salary)

    @property
    def annual_salary(self) -> float:
        """Return annual salary."""
        return self._annual_salary

    def monthly_pay(self) -> float:
        """Compute fixed monthly pay."""
        return round(self._annual_salary / 12.0, 2)


class HourlyEmployee(Employee):
    """Contractor/staff paid by hours worked and hourly rate."""

    def __init__(
        self,
        name: str,
        employee_id: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(name, employee_id)
        if hourly_rate < 0 or hours_worked < 0:
            raise ValueError("hourly_rate and hours_worked must be non-negative")
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def monthly_pay(self) -> float:
        """Compute monthly pay with 1.5x overtime above 160 hours."""
        regular_hours = min(self.hours_worked, 160.0)
        overtime_hours = max(0.0, self.hours_worked - 160.0)
        pay = (regular_hours * self.hourly_rate) + (
            overtime_hours * self.hourly_rate * 1.5
        )
        return round(pay, 2)


def calculate_total_payroll(employees: list[Employee]) -> float:
    """Polymorphically sum monthly pay across any mix of Employee subclasses."""
    return round(sum(emp.monthly_pay() for emp in employees), 2)


def main() -> None:
    """Demonstrate inheritance and polymorphic payroll calculation."""
    staff: list[Employee] = [
        SalariedEmployee("Nirav Vala", "EMP-001", 72_000.0),
        HourlyEmployee("Asha", "EMP-002", hourly_rate=20.0, hours_worked=170.0),
    ]

    assert staff[0].monthly_pay() == 6000.0
    assert staff[1].monthly_pay() == 3500.0  # 160*20 + 10*30
    assert calculate_total_payroll(staff) == 9500.0

    for member in staff:
        print(member.summary())
    print(f"Total monthly payroll: ${calculate_total_payroll(staff):.2f}")


if __name__ == "__main__":
    main()
