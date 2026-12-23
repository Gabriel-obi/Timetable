from django import forms
from .models import TimetableEntry

class TimetableEntryForm(forms.ModelForm):
    class Meta:
        model = TimetableEntry
        fields = ['course_code', 'course_title', 'lecture_venue', 'day', 'start_time', 'end_time']
        widgets = {
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get("start_time")
        end_time = cleaned_data.get("end_time")
        lecture_venue = cleaned_data.get("lecture_venue")

        # Check for scheduling conflicts
        if start_time and end_time and lecture_venue:
            conflicting_entries = TimetableEntry.objects.filter(
                lecture_venue=lecture_venue,
                day=cleaned_data.get("day"),
                start_time__lt=end_time,
                end_time__gt=start_time
            )
            if conflicting_entries.exists():
                raise forms.ValidationError("This time slot conflicts with an existing class in the same venue.")

        return cleaned_data