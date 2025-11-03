from django.shortcuts import render

def home(request):
    context = {
        'site_name': 'The Business of Coaching'
    }
    return render(request, 'pages/home.html', context)
