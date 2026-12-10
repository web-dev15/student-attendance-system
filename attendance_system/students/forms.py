from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "department", "year", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():  # add Bootstrap styling
            field.widget.attrs["class"] = "form-control"
        self.fields["year"].widget.attrs["class"] = "form-select"
