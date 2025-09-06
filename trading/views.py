from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .models import CustomUser
from .models import MissionImage
from .models import StockSection
from .models import StockImage
from .models import MutualFundSection
from .models import MutualFundImage
from .models import PersonalSection, PersonalImage
import random
from django.core.mail import send_mail
from .forms import PartnerForm
from .models import PartnerBanner
from .models import HomeGallery

# Home page

def home(request):
    gallery_images = HomeGallery.objects.all()
    return render(request, "trading/home.html", {"gallery_images": gallery_images})
def partner(request):
    banner = PartnerBanner.objects.first()
    otp = None

    if request.method == "POST":
        form = PartnerForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            otp = random.randint(100000, 999999)

            # ✅ Send OTP from your email
            send_mail(
                subject="Your TRACO Partner OTP",
                message=f"Hello {form.cleaned_data['name']},\n\nYour OTP is: {otp}",
                from_email="youremail@example.com",  # Replace with your email
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, f"OTP sent to {email}")
    else:
        form = PartnerForm()

    return render(request, "trading/partner.html", {"form": form, "banner": banner})


def stocks_view(request):
    section = StockSection.objects.last()  # latest section (main_image, star1, star2)
    stock_images = StockImage.objects.all()[:3]  # fetch only 3 images from StockImage

    return render(request, "trading/stocks.html", {
        "section": section,
        "stock_images": stock_images,
        "active_tab": "stocks"
    })

def mutual(request):
    section = MutualFundSection.objects.last()
    mutual_images = MutualFundImage.objects.all()[:3]
    return render(request, "trading/mutual.html", {
        "section": section,
        "mutual_images": mutual_images,
        "active_tab": "mutual"
    })
def about_view(request):
    mission_image = MissionImage.objects.last()  # get latest uploaded image
    return render(request, 'trading/about.html', {
        'mission_image': mission_image
    })

def register_view(request):
    if request.method == "POST":
        name = request.POST.get("name").strip()
        mobile = request.POST.get("mobile").strip()
        email = request.POST.get("email").strip()
        password = request.POST.get("password").strip()
        confirm_password = request.POST.get("confirmPassword").strip()

        # Server-side validation (even though you have JS)
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        # Split name into first_name and last_name
        first_name, *last_name = name.split(" ")
        last_name = " ".join(last_name) if last_name else ""

        # Create user
        CustomUser.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")

    return render(request, "trading/register.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email").strip()
        password = request.POST.get("password").strip()

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password.")
            return redirect("login")

    return render(request, "trading/login.html")

# Logout
def logout_view(request):
    logout(request)
    return redirect("login")


def futures_view(request):
    section = StockSection.objects.last()  # latest section (main_image, star1, star2)
    stock_images = StockImage.objects.all()[:3]  # fetch only 3 images from StockImage

    return render(request, "trading/futures.html", {
        "section": section,
        "stock_images": stock_images,
        "active_tab": "futures"
    })
def personal(request):
    section = PersonalSection.objects.first()
    personal_images = PersonalImage.objects.all()[:3]  # show only 3
    return render(request, "trading/personal.html", {
        "section": section,
        "personal_images": personal_images,
        "active_tab": "personal",
    })