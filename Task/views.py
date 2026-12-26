from django.shortcuts import render,redirect
from .models import Tasks
from .form import TaskForm
from datetime import date
# Create your views here.
def alltask(request):
    data=Tasks.objects.filter(user=request.user)
    context={
        "data":data
    }
    return render(request,"task/alltask.html",context)

def addtask(request):
    if(request.method=="POST"):
        myform=TaskForm(request.POST)
        context={
            "myform":myform
        }
        today=date.today()

        if(myform.is_valid()):
            task=myform.save(commit=False)
            task.user=request.user
            task.save()
            return redirect("alltask")
    else:
        myform=TaskForm()
        context={
                    "myform":myform
                }
    return render(request,"task/addtask.html",context)




def updatetask(request,id):
    data=Tasks.objects.get(id=id)
    if(data.user==request.user):
        if(request.method=="POST"):
            myform=TaskForm(request.POST,instance=data)
            context={
                            "myform":myform
                        }

            if(myform.is_valid()):
                myform.save()
                return redirect(alltask)

        else:
            myform=TaskForm(instance=data)
            context={
                "myform":myform
            }
    else:
        context={
            "Error":"You Can't Update someone else task"
        }
    return render(request,"task/updatetask.html",context)

def deletetask(request,id):
    data=Tasks.objects.get(id=id)
    if(data.user==request.user):
        data.delete()
        return redirect("alltask")
    else:
        context={
            "Error":"You Can't Delete someone else task"
        }
    return render(request,"task/deletetask.html",context)


