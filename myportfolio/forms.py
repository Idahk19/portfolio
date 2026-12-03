from django import forms
from .models import ContactMessage

INPUT = (
    "w-full rounded-lg border border-white/10 bg-zinc-950 px-4 py-2.5 text-zinc-100 "
    "placeholder-zinc-500 focus:border-orange-500 focus:outline-none "
    "focus:ring-2 focus:ring-orange-500/30"
)


class ContactForm(forms.ModelForm):
    # Hidden spam trap: real visitors never see or fill this in
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}),
    )

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": INPUT, "placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"class": INPUT, "placeholder": "you@example.com"}),
            "subject": forms.TextInput(attrs={"class": INPUT, "placeholder": "What is this about?"}),
            "message": forms.Textarea(attrs={"class": INPUT, "rows": 6, "placeholder": "Your message"}),
        }

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Spam detected.")
        return ""