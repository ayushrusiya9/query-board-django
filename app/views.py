from django.shortcuts import render,redirect
from .models import Query

# Create your views here.
def landing_page(request):
    return render(request, 'landing.html')

def login_view(request):

    users = {
        "admin@gmail.com": {"password": "admin123", "role": "admin"},
        "user@gmail.com": {"password": "user123", "role": "user"},
    }

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        if email in users and users[email]["password"] == password:
            request.session["email"] = email
            request.session["role"] = users[email]["role"]

            if users[email]["role"] == "admin":
                return redirect("admin_dashboard")
            else:
                return redirect("user_dashboard")
    return render(request, "login.html")


def user_dashboard(request):
    user_email = request.session.get("email")

    if request.method == "POST":
        Query.objects.create(
            name=request.POST.get("name"),
            email=user_email,
            query=request.POST.get("query")
        )

    queries = Query.objects.all().filter(email=user_email)
    return render(request, "user_dashboard.html", {"queries": queries})

# using session
# def user_dashboard(request):
#     if "email" not in request.session:
#         return redirect("login")

#     email = request.session["email"]
#     queries = request.session.get("queries", [])

#     # sirf apni queries
#     user_queries = [q for q in queries if q["email"] == email]

#     return render(request, "user_dashboard.html", {
#         "queries": user_queries
#     })


def add_query(request):
    if request.method == "POST":
        user_email = request.session.get("email")
        Query.objects.create(
            name=request.POST.get("name"),
            email=user_email,
            query=request.POST.get("query")
        )
        return redirect("user_dashboard")
    return render(request, "user_dashboard.html",{"add_query":True})

# using session
# def add_query(request):
#     if request.method == "POST":
#         queries = request.session.get("queries", [])

#         new_query = {
#             "id": len(queries) + 1,
#             "name": request.POST.get("name"),
#             "email": request.session.get("email"),
#             "query": request.POST.get("query"),
#             "status": "Pending",
#             "solution": ""
#         }
#         queries.append(new_query)
#         request.session["queries"] = queries

#         return redirect("user_dashboard")

#     return render(request, "user_dashboard.html", {"add_query": True})

def admin_dashboard(request):
    queries = Query.objects.all()
    return render(request, "admin_dashboard.html", {"queries": queries})

# # using sessio
# def admin_dashboard(request):
#     queries = request.session.get("queries", [])
#     return render(request, "admin_dashboard.html", {"queries": queries})

def solve_query(request, id):
    if request.session.get("role") != "admin":
        return redirect("login")

    query = Query.objects.get(id=id)

    if request.method == "POST":
        query.solution = request.POST.get("solution")
        query.status = "Done"
        query.save()
        return redirect("admin_dashboard")

    return render(request, "solve_query.html", {"query": query})

# using session
# def solve_query(request, id):
#     if request.session.get("role") != "admin":
#         return redirect("login")

#     queries = request.session.get("queries", [])

#     query = next((q for q in queries if q["id"] == id), None)

#     if request.method == "POST":
#         query["solution"] = request.POST.get("solution")
#         query["status"] = "Done"
#         request.session["queries"] = queries
#         return redirect("admin_dashboard")

#     return render(request, "solve_query.html", {"query": query})


def log_out(request):
    request.session.flush()
    return redirect("landing")