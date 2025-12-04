from django.shortcuts import render, redirect
from .models import Expense, Salary, MonthlyReward
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "fiapp/register.html", {"error": "Username already exists"})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("salary_input")

    return render(request, "fiapp/register.html")



def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect("salary_input")
        else:
            return render(request, "fiapp/login.html", {"error": "Invalid login"})

    return render(request, "fiapp/login.html")



def logout_view(request):
    logout(request)
    return redirect("login")



@login_required
def salary_input(request):

    salary_obj = Salary.objects.filter(user=request.user).first()

    if request.method == "POST":
        amount = int(request.POST.get("salary", 0))

        if salary_obj:
            salary_obj.amount = amount
            salary_obj.save()
        else:
            Salary.objects.create(
                user=request.user,
                amount=amount
            )

        return redirect("expenses")

    return render(request, "fiapp/salaryinput.html")



@login_required
def expenses(request):
    salary_obj = Salary.objects.filter(user=request.user).first()
    expenses = Expense.objects.filter(user=request.user)
    total_spent = sum(e.price for e in expenses)

    reward_available = salary_obj and total_spent < salary_obj.amount

    if request.method == "POST":
        name = request.POST.get("name")
        price = int(request.POST.get("price", 0))

        Expense.objects.create(
            user=request.user,
            name=name,
            price=price
        )

        return redirect("expenses")

    remaining = salary_obj.amount - total_spent if salary_obj else 0
    reward_active = remaining > 0

    context = {
        "salary": salary_obj.amount if salary_obj else 0,
        "expenses": expenses,
        "total": total_spent,
        "remaining": remaining,
        "reward": reward_available,
        "reward_active": reward_active,
    }
    return render(request, "fiapp/index.html", context)



@login_required
def update_expense(request, id):
    expense = Expense.objects.get(id=id)

    if request.method == "POST":
        expense.name = request.POST.get("name")
        expense.price = int(request.POST.get("price", 0))
        expense.save()
        return redirect("expenses")

    return render(request, "fiapp/update.html", {"expense": expense})



@login_required
def delete_expense(request, id):
    Expense.objects.filter(id=id, user=request.user).delete()
    return redirect("expenses")



@login_required
def summary_view(request):
    salary_obj = Salary.objects.filter(user=request.user).first()
    expenses = Expense.objects.filter(user=request.user)
    total_spent = sum(e.price for e in expenses)

    salary = salary_obj.amount if salary_obj else 0
    spent = total_spent

    context = {
        "salary": salary,
        "spent": spent,
    }
    return render(request, "fiapp/summary.html", context)



@login_required
def reward_view(request):

    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    if request.method == "POST":
        month = request.POST.get("month")
        saved = int(request.POST.get("saved"))
        reward_item = request.POST.get("reward")

        MonthlyReward.objects.create(
            month=month,
            saved_amount=saved,
            reward_item=reward_item
        )

    return render(request, "fiapp/reward.html", {"months": months})


@login_required
def reward_view(request):

    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    message = None
    last_saved = None

    if request.method == "POST":
        month = request.POST.get("month")
        saved = int(request.POST.get("saved"))
        reward_item = request.POST.get("reward")

        
        if MonthlyReward.objects.filter(user=request.user, month=month).exists():
            message = "You have already saved data for this month."
        else:
            last_saved = MonthlyReward.objects.create(
                user=request.user,
                month=month,
                saved_amount=saved,
                reward_item=reward_item
            )

    return render(request, "fiapp/reward.html", {
        "months": months,
        "message": message,
        "saved": last_saved
    })

@login_required
def reward_summary_view(request):
    rewards = MonthlyReward.objects.filter(user=request.user)

    return render(request, "fiapp/rewardview.html", {
        "rewards": rewards
    })