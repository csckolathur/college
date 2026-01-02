from django.shortcuts import render, redirect, get_object_or_404
from .forms import MarkEntryForm
from .models import Student
# Create your views here.

def home(request):
    return render(request,'index.html')


def showmarkentry(request):
    msg=''
    if request.method == "POST":
        frm = MarkEntryForm(request.POST)
        if frm.is_valid():
            msg = 'Data Saved Successfully'
            frm.save()
            frm = MarkEntryForm()
    else:
        frm = MarkEntryForm()
    return render(request, 'markentry.html', {'values': frm,'status':msg})

def showmark(request):
    rows = Student.objects.all()
    marks = []
    for x in rows:
        x.tot = x.maths + x.tamil + x.english + x.social + x.science
        # Pass / Fail logic
        if (x.maths >= 35 and x.tamil >= 35 and x.english >= 35  and x.science >= 35 and x.social >= 35):
            x.result = "PASS"
        else:
            x.result = "FAIL"
        marks.append(x)

    return render(request, 'displaymarks.html', {'marks': marks})


def showmarkdetail(request, rno):
    try:
        x = Student.objects.get(rollnumber=rno)
        # Total calculation
        x.tot = x.maths + x.tamil + x.english + x.science + x.social

        # Pass / Fail logic
        if (x.maths >= 35 and x.tamil >= 35 and x.english >= 35
            and x.science >= 35 and x.social >= 35):
            x.result = "PASS"
        else:
            x.result = "FAIL"
        return render(request, 'markdetails.html', {'s': x})
    except 	Student.DoesNotExist:
        return redirect('editstudent','Student Not Found')


def editstudent(request,msg):
     if request.method == "POST":
        rno = request.POST.get('rno')
        if rno:   # important validation
           return redirect('showmarkdetails', rno)
 
     return render(request, 'update_student.html',{'msg':msg})




def editstudentdetail(request, rno):
    student = get_object_or_404(Student, rollnumber=rno)

    if request.method == "POST":
        form = MarkEntryForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return render(request, 'update_student.html',{'msg':'Search Student'})
    else:
        form = MarkEntryForm(instance=student)

    return render(request, 'editstudent.html', {'form': form})