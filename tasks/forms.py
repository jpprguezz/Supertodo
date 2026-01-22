from django import forms

from .models import Task


class AddTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'slug', 'description', 'completed']


class EditTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'slug', 'description', 'completed']


class DeleteTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'slug', 'description', 'completed']
