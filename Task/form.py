from django import forms
from .models import Tasks

class TaskForm(forms.ModelForm):
    class Meta:
        model=Tasks

        fields=['title','desc','created_at','due_date']

        widgets={
            'due_date':forms.DateInput(
                attrs={
                    'type':'date'
                }
            ),
            'created_at':forms.DateInput(
                                    attrs={
                                        'type':'date'
                                    }
                                )
        }


    def clean(self):
        cleaned_data=super().clean()
        due_date=cleaned_data.get('due_date')
        created_at=cleaned_data.get('created_at')
        if(due_date<created_at):
            raise forms.ValidationError(
                "Due Date cannot be earlir than the task creation date"
            )
        return cleaned_data
        

        

    # created_at=forms.CharField(
    #     label="Created At",
    #     widget=forms.DateField(

    #     )
    # )

    # due_date=forms.CharField(
    #     label="Due Date",
    #     widget=forms.DateField()
    # )


    # is_completed=forms.BooleanField(
    #     label="Status",
    
    # )