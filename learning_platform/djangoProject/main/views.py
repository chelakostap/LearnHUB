from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages


def home(request):
    return render(request, 'main.html')


def login_page(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")  # student / teacher

        # 1) шукаємо юзера по USERNAME, бо username = email
        user_obj = User.objects.filter(username=email).first()

        if not user_obj:
            messages.error(request, "Користувача з такою поштою не існує")
            return render(request, "login.html")

        # 2) логін через username (email)
        user = authenticate(request, username=email, password=password)

        if user is None:
            messages.error(request, "Невірний email або пароль")
            return render(request, "login.html")

        # 3) успішний вхід
        login(request, user)

        # 4) редірект залежно від ролі
        if role == "student":
            return redirect("/student/dashboard/")
        elif role == "teacher":
            return redirect("/teacher/dashboard/")
        else:
            return redirect("/")

    return render(request, "login.html")

def register_page(request):
    if request.method == "POST":
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        role = request.POST.get("role")  # "student" або "teacher"

        if User.objects.filter(email=email).exists():
            messages.error(request, "Користувач з такою поштою вже існує")
            return render(request, "register.html")

        # створюємо користувача
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # на майбутнє можна буде зберегти роль у моделі профілю
        request.session["role"] = role

        login(request, user)

        # після реєстрації теж кидаємо в потрібний кабінет
        if role == "student":
            return redirect("/student/dashboard/")
        elif role == "teacher":
            return redirect("/teacher/dashboard/")
        else:
            return redirect("/")

    return render(request, "register.html")


def custom_logout(request):
    logout(request)
    return redirect("/")


# тимчасові сторінки кабінетів — просто щоб перевірити, що редірект працює
def student_dashboard(request):
    return render(request, "student_dashboard.html")


def teacher_dashboard(request):
    return render(request, "teacher_dashboard.html")

def lesson_html(request):
    return render(request, "lesson_html.html")