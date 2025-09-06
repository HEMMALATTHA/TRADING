from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

# Custom user manager
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, first_name=None, last_name=None, **extra_fields):
        """
        Create and save a User with the given email and password.
        """
        if not email:
            raise ValueError('The Email must be set')
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            first_name=first_name,
            last_name=last_name,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, first_name=None, last_name=None, **extra_fields):
        """
        Create and save a SuperUser with the given email and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, first_name, last_name, **extra_fields)


# Custom user model
class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'          # login field
    REQUIRED_FIELDS = ['first_name', 'last_name']  # required when creating superuser

    def __str__(self):
        return self.email
class MissionImage(models.Model):
    image = models.ImageField(upload_to='mission/', blank=True, null=True)

    def __str__(self):
        return f"Mission Image {self.id}"
    

class StockSection(models.Model):
    main_image = models.ImageField(upload_to="stocks/")
    star1 = models.ImageField(upload_to="stocks/", blank=True, null=True)
    star2 = models.ImageField(upload_to="stocks/", blank=True, null=True)

    def __str__(self):
        return "Stocks Section Images"
    
class StockImage(models.Model):
    image = models.ImageField(upload_to="stocks/")

    def __str__(self):
        return f"Stock Image {self.id}"

# For Stocks
class StockSection(models.Model):
    main_image = models.ImageField(upload_to="stocks/")
    star1 = models.ImageField(upload_to="stocks/", blank=True, null=True)
    star2 = models.ImageField(upload_to="stocks/", blank=True, null=True)

    def __str__(self):
        return "Stocks Section Images"
    
class StockImage(models.Model):
    image = models.ImageField(upload_to="stocks/")

    def __str__(self):
        return f"Stock Image {self.id}"


# For Mutual Funds
class MutualFundSection(models.Model):
    main_image = models.ImageField(upload_to="mutualfunds/")
    star1 = models.ImageField(upload_to="mutualfunds/", blank=True, null=True)
    star2 = models.ImageField(upload_to="mutualfunds/", blank=True, null=True)

    def __str__(self):
        return "Mutual Funds Section Images"

class MutualFundImage(models.Model):
    image = models.ImageField(upload_to="mutualfunds/")

    def __str__(self):
        return f"Mutual Fund Image {self.id}"
    
class PersonalSection(models.Model):
    main_image = models.ImageField(upload_to="personal/")
    star1 = models.ImageField(upload_to="personal/", blank=True, null=True)
    star2 = models.ImageField(upload_to="personal/", blank=True, null=True)

    def __str__(self):
        return "Personal Finance Section Images"

class PersonalImage(models.Model):
    image = models.ImageField(upload_to="personal/")

    def __str__(self):
        return f"Personal Finance Image {self.id}"
    
class PartnerBanner(models.Model):
    image = models.ImageField(upload_to="partners/")

    def __str__(self):
        return f"Partner Banner {self.id}"
class HomeGallery(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="home_gallery/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"
