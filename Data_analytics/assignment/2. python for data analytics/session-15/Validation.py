# Program: UPI ID Validation

class InvalidUpiId(Exception):
    pass

def validate_upi_id(upi_id):
    if not upi_id or upi_id.count("@") != 1:
        raise InvalidUpiId("Invalid UPI ID")
    return True

for upi in ["chaishop@upi", "rahul@okaxis", "", "abcupi", "test@@upi"]:
    try:
        validate_upi_id(upi)
        print(upi, "VALID")
    except InvalidUpiId as e:
        print(upi, e)