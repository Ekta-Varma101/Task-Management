from django.shortcuts import render,redirect,get_object_or_404
from .LoginForm import LoginForms
from django.contrib.auth import authenticate,login,logout
from .SignupForm import SignupForms
from datetime import date,timedelta
from Task.models import Tasks
import calendar
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request,"home.html")

def login_user(request):
    if(request.method=="POST"):
        myform=LoginForms(request.POST)
        context={
                            "myform":myform
                        }

        if(myform.is_valid()):
            username=myform.cleaned_data['username']
            password=myform.cleaned_data['password']


            user=authenticate(
                request,
                username=username,
                password=password
            )

            if(user is not None):
                login(request,user)
                return redirect("dashboard")
            else:
                myform.add_error(
                    None,
                    "Invalid User"
                )
    else:
        myform=LoginForms
        context={
            "myform":myform
        }
    return render(request,"login.html",context)

def signup(request):
    if(request.method=="POST"):
        myform=SignupForms(request.POST)
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            u=myform.save(commit=False)
            u.set_password(
                myform.cleaned_data['password']
            )
            u.save()
            login(request,u)
            return redirect("dashboard")
    else:
        myform=SignupForms()
        context={
            "myform":myform
        }
    return render(request,"signup.html",context)

@login_required(login_url="login_user")
def dashboard(request):
    total_task=Tasks.objects.filter(user=request.user)
    completed_task=Tasks.objects.filter(user=request.user,is_completed=True)
    pending_task=Tasks.objects.filter(user=request.user,is_completed=False)
    high=Tasks.objects.filter(user=request.user,is_completed=False,due_date__gte=date.today(),due_date__lte=date.today()+timedelta(days=3))
    medium=Tasks.objects.filter(user=request.user,is_completed=False,due_date__gt=date.today()+timedelta(days=3),due_date__lte=date.today()+timedelta(days=5))
    low=Tasks.objects.filter(user=request.user,is_completed=False,due_date__gt=date.today()+timedelta(days=5))
    
    
    # Calendar
    today = date.today()

    try:
        year = int(request.GET.get('year', today.year))
        month = int(request.GET.get('month', today.month))

        if not (1900 <= year <= 9998 and 1 <= month <= 12):
            raise ValueError
    except (ValueError, TypeError):
        year = today.year
        month = today.month

    try:
        selected_date = date.fromisoformat(
            request.GET.get('date', today.isoformat())
        )
    except (ValueError, TypeError):
        selected_date = today

    if selected_date.year != year or selected_date.month != month:
        selected_date = date(year, month, 1)

    cal = calendar.Calendar(firstweekday=0)
    calendar_weeks = cal.monthdatescalendar(year, month)

    selected_tasks = Tasks.objects.filter(
        user=request.user,
        due_date=selected_date
    ).order_by('due_date')

    previous_month = date(year, month, 1) - timedelta(days=1)

    next_month = (
        date(year, month, calendar.monthrange(year, month)[1])
        + timedelta(days=1)
    )
    context={
        "total_task":total_task,
        "completed_task":completed_task,
        "pending_task":pending_task,
        "low":low,
        "high":high,
        "medium":medium,
        "calendar_weeks": calendar_weeks,
        "selected_date": selected_date,
        "selected_tasks": selected_tasks,
        "month_name": calendar.month_name[month],
        "year": year,
        "month": month,
        "previous_month": previous_month,
        "next_month": next_month,
    }

    return render(request,"dashboard.html",context)

def remaindars(request):
    tomorrow=date.today()+timedelta(days=1)
    remain_task=Tasks.objects.filter(
            user=request.user,
            is_completed=False,
            due_date=tomorrow
        )
    context={
        "remain_task":remain_task
    }
    return render(request,"remaindars.html",context)

def overdued(request):
    today=date.today()
    overdue=Tasks.objects.filter(user=request.user,is_completed=False,due_date__lt=today)
    context={
        "overdue":overdue
    }
    return render(request,"overdued.html",context)

def toggle_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(
            Tasks,
            id=task_id,
            user=request.user
        )

        if not task.is_completed:
            task.is_completed = True
            task.save(update_fields=['is_completed'])

    return redirect('alltask')

def logout_user(request):
    logout(request)
    return redirect("login_user")
    
