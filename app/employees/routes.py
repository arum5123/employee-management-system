from flask import (
    render_template,
    redirect,
    url_for,
    flash
)

from app import db
from app.employees import employees_bp
from app.employees.forms import EmployeeForm
from app.models import Employee


@employees_bp.route("/")
def list_employees():
    employees = Employee.query.order_by(
        Employee.id.desc()
    ).all()

    return render_template(
        "employees/list.html",
        employees=employees
    )


@employees_bp.route("/new", methods=["GET", "POST"])
def add_employee():

    form = EmployeeForm()

    if form.validate_on_submit():

        employee_code = form.employee_code.data.strip()
        email = form.email.data.strip().lower()

        existing_code = Employee.query.filter_by(
            employee_code=employee_code
        ).first()

        existing_email = Employee.query.filter_by(
            email=email
        ).first()

        if existing_code:
            flash("Employee code already exists!", "danger")

        elif existing_email:
            flash("Email address already exists!", "danger")

        else:
            employee = Employee(
                employee_code=employee_code,
                first_name=form.first_name.data.strip(),
                last_name=form.last_name.data.strip(),
                email=email,
                phone=form.phone.data,
                job_title=form.job_title.data,
                joining_date=form.joining_date.data,
                status=form.status.data
            )

            db.session.add(employee)
            db.session.commit()

            flash("Employee added successfully!", "success")

            return redirect(
                url_for("employees.list_employees")
            )

    return render_template(
        "employees/add.html",
        form=form
    )
