from django.shortcuts import render

# Create your views here.

# my notes: The dot (.) means the current package—in this case, the diagnostics application.
from .traceback_parser import get_exception_line

def debugger(request):
    result = None
    submitted_track = ""

    if request.method == "POST":
        submitted_track = request.POST.get(
            "traceback_text", "" #
        )
        result = get_exception_line(submitted_track)

    return render(
        request, 
        "diagnostics/index.html",
        {
            "result":result,
            "submitted_traceback": submitted_track
        }
    )