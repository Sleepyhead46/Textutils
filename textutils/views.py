from django.http import HttpResponse
from django.shortcuts import render

#def index(request):
#    return HttpResponse('<h1>Hello, world! This is the index view of the textutils app.</h1>')

def about(request):
    return HttpResponse('This is the about page of the textutils app. Here you can find information about the application and its features.')


def uurls(request):
    return HttpResponse('''<h1>Welcome<h1> 
                        <a href="https://www.freecodecamp.org/news/author/udemezue/"> To Udemezues FreeCodeCamp Profile</a><br>
                        <a href="https://www.youtube.com/watch?v=AepgWsROO4k&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=8">Watch the video on YouTube</a><br>
                        <a href="https://www.w3schools.com/django/  django_views.php">Learn more about Django views</a><br>
                        <a href="https://www.djangoproject.com/">Visit the official Django website</a>''')



def index(request):
    return render(request, 'index.html')


def analyze(request):
    #Get the text
    djtext = request.POST.get('text', 'default')

    # Check checkbox values
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')

    #Check which checkbox is on
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char

        params = {'purpose':'Removed Punctuations', 'analyzed_text': analyzed}
        djtext = analyzed

    if(fullcaps=="on"):
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()

        params = {'purpose': 'Changed to Uppercase', 'analyzed_text': analyzed}
        djtext = analyzed

    if(extraspaceremover=="on"):
        analyzed = ""
        for index, char in enumerate(djtext):
            if not(djtext[index] == " " and djtext[index+1]==" "):
                analyzed = analyzed + char

        params = {'purpose': 'Removed NewLines', 'analyzed_text': analyzed}
        djtext = analyzed

    if (newlineremover == "on"):
        analyzed = ""
        for char in djtext:
            if char != "\n" and char!="\r":
                analyzed = analyzed + char

        params = {'purpose': 'Removed NewLines', 'analyzed_text': analyzed}

    if(removepunc != "on" and newlineremover!="on" and extraspaceremover!="on" and fullcaps!="on"):
        return HttpResponse("please select any operation and try again")

    return render(request, 'analyze.html', params)

    
    
     
# def capitalize(request):
#     return HttpResponse('Capitalize First Letter')

# def newlineremove(request):
#     return HttpResponse('newlineremove')


# def spaceremove(request):
#     return HttpResponse('spaceremove')

# def charcount(request):
#     return HttpResponse('charcount')