from repositories import donate_repository

def create_donation(name, email, amount, message=None):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    return donate_repository.create_donate(
        name=name,
        email=email,
        amount=amount,
        message=message,
    )

def process_payment(donate_id: int, payment_method: str):
    """
    בודקת את סוג התשלום ומכינה את המידע הדרוש למשתמש
    """
    donate = donate_repository.get_by_id(donate_id)
    if not donate:
        raise ValueError("Donation not found")

    if payment_method == "credit_card":
        # מחזיר הודעה להמשך תשלום בכרטיס (חלון להזנת פרטים)
        return {
            "donate_id": donate_id,
            "payment_method": "credit_card",
            "message": "Open credit card payment window"
        }

    elif payment_method == "bank_transfer":
        # מחזיר את פרטי הבנק לביצוע העברה
        return {
            "donate_id": donate_id,
            "payment_method": "bank_transfer",
            "bank_account": "123-456-789",
            "bank_name": "Example Bank",
            "message": "Use these bank details to complete the transfer"
        }

    elif payment_method == "bit":
        # מחזיר את מספר הטלפון / לינק לביצוע ביט
        return {
            "donate_id": donate_id,
            "payment_method": "bit",
            "phone_number": "+972500000000",
            "message": "Use this phone number to send the payment via Bit"
        }

    else:
        raise ValueError("Unsupported payment method")

def mark_payment_success(donate_id: int, transaction_id: str):
    return donate_repository.update_payment_status(
        donate_id=donate_id,
        payment_status="paid",
        transaction_id=transaction_id
    )

def get_all_donations():
    return donate_repository.get_all_donations()
