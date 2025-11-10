import pyotp

def generate_mfa_secret():
    """Generate and return a new MFA secret key."""
    return pyotp.random_base32()

def get_otp(secret):
    """Generate a current OTP using the stored secret."""
    totp = pyotp.TOTP(secret)
    return totp.now()

def verify_otp(secret, user_otp, valid_window=1):
    """
    Verify the OTP against the stored secret.
    valid_window allows a ±30s tolerance.
    """
    totp = pyotp.TOTP(secret)
    return totp.verify(user_otp, valid_window=valid_window)
