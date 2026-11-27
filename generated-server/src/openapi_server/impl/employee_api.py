from typing import List

from openapi_server.apis.employee_api_base import BaseEmployeeApi
from openapi_server.models.employee import Employee
from openapi_server.models.employee_create import EmployeeCreate


employees: List[Employee] = []


class EmployeeApi(BaseEmployeeApi):
    async def get_employees(self) -> List[Employee]:
        return employees

    async def create_employee(self, employee_create: EmployeeCreate) -> Employee:
        employee = Employee(id=len(employees) + 1, **employee_create.model_dump())
        employees.append(employee)
        return employee