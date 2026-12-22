from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    DateField,
    SelectField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Length,
    Optional,
    Regexp
)


class EmployeeForm(FlaskForm):

    employee_code = StringField(
        "Employee Code",
        validators=[DataRequired(), Length(max=20)]
    )

    first_name = StringField(
        "First Name",
        validators=[DataRequired(), Length(max=100)]
    )

    last_name = StringField(
        "Last Name",
        validators=[DataRequired(), Length(max=100)]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Length(max=120),
            Regexp(
                r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                message="Enter a valid email address."
            )
        ]
    )

    phone = StringField(
        "Phone",
        validators=[Optional(), Length(max=20)]
    )

    job_title = StringField(
        "Job Title",
        validators=[Optional(), Length(max=100)]
    )

    joining_date = DateField(
        "Joining Date",
        format="%Y-%m-%d",
        validators=[Optional()]
    )

    status = SelectField(
        "Status",
        choices=[
            ("Active", "Active"),
            ("Inactive", "Inactive")
        ],
        validators=[DataRequired()]
    )

    submit = SubmitField("Save Employee")
