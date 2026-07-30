from app.models import *
from django import forms


class TopicMF(forms.ModelForm):
    class Meta:
        model = Topic
        fields = '__all__'

class WebpageMF(forms.ModelForm):
    class Meta:
        model = Webpage
        fields = '__all__'
    Re_Email = forms.EmailField()
    Botcatchecher = forms.CharField(widget=forms.HiddenInput,required=False)

    
    def clean(self):
        e = self.cleaned_data['Email']
        re = self.cleaned_data['Re_Email']
        Name = self.cleaned_data['Name']
        if e!=re or len(Name)<5:
            raise forms.ValidationError('Email not valid')
    
    def clean_Botcatcher(self):
        bot = self.cleaned_data['Botcatcher']
        if len(bot)>0:
            raise forms.ValidationError('Bot has catched')


class AccessrecordMF(forms.ModelForm):
    class Meta:
        model = Accessrecord
        fields = '__all__'
        #exclude = ['Author']
        labels = {'Author':'Au'}
        help_texts={'Name':'Please select one topic'}
        widgets = {'Author':forms.PasswordInput}

