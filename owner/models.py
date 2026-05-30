from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class District(models.Model):
    district_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.district_name
        
class Admin(models.Model):
    admin_name = models.CharField(max_length=50, unique=True)
    admin_password = models.CharField(max_length=128)  # Store hashed password

    def save(self, *args, **kwargs):
        """ Hash the password before saving if it's not already hashed """
        if not self.admin_password.startswith('pbkdf2_sha256$'):  # Prevent re-hashing
            self.admin_password = make_password(self.admin_password)
        super().save(*args, **kwargs)

    def verify_password(self, raw_password):
        """ Verify the entered password against the stored hash """
        return check_password(raw_password, self.admin_password)

    def __str__(self):
        return self.admin_name
        


