from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    request,
)
from sqlalchemy import or_

from app import db
from app.employees import employees_bp
from app.employees.forms import EmployeeForm
from app.models import Employee


@employees_bp.route("/")
def list_employees():

    search = request.args.get("q", "").strip()
    page = max(request.args.get("page", 1, type=int), 1)

    query = Employee.query

    # Search employees
    if search:
        search_term = f"%{search}%"

        query = query.filter(
            or_(
                Employee.employee_code.ilike(search_term),
                Employee.first_name.ilike(search_term),
                Employee.last_name.ilike(search_term),
                db.func.concat(
                    Employee.first_name,
                    " ",
                    Employee.last_name
                ).ilike(search_term),
                Employee.email.ilike(search_term),
                Employee.job_title.ilike(search_term)
            )
        )

    # Pagination: 10 employees per page
    pagination = query.order_by(
        Employee.id.desc()
    ).paginate(
        page=page,
        per_page=10,
        error_out=False
    )

    return render_template(
        "employees/list.html",
        employees=pagination.items,
        pagination=pagination,
        search=search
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
@employees_bp.route("/edit/<int:employee_id>", methods=["GET", "POST"])
def edit_employee(employee_id):

    employee = db.get_or_404(Employee, employee_id)

    form = EmployeeForm(obj=employee)

    if form.validate_on_submit():

        employee_code = form.employee_code.data.strip()
        email = form.email.data.strip().lower()

        # Check duplicate employee code
        existing_code = Employee.query.filter(
            Employee.employee_code == employee_code,
            Employee.id != employee.id
        ).first()

        # Check duplicate email
        existing_email = Employee.query.filter(
            Employee.email == email,
            Employee.id != employee.id
        ).first()

        if existing_code:
            flash("Employee code already exists!", "danger")

        elif existing_email:
            flash("Email address already exists!", "danger")

        else:
            employee.employee_code = employee_code
            employee.first_name = form.first_name.data.strip()
            employee.last_name = form.last_name.data.strip()
            employee.email = email
            employee.phone = form.phone.data
            employee.job_title = form.job_title.data
            employee.joining_date = form.joining_date.data
            employee.status = form.status.data

            db.session.commit()

            flash("Employee updated successfully!", "success")

            return redirect(
                url_for("employees.list_employees")
            )

    return render_template(
        "employees/edit.html",
        form=form,
        employee=employee
    )
@employees_bp.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):

    employee = db.get_or_404(Employee, employee_id)

    employee_code = employee.employee_code

    db.session.delete(employee)
    db.session.commit()

    flash(
        f"Employee {employee_code} deleted successfully!",
        "success"
    )

    return redirect(
        url_for("employees.list_employees")
    )
