FREE_HOURS =2
RATE = 8
DAILY_CAP =RATE * 5
MIN_LEN =9
MAX_LIN = MIN_LEN

def parking_fee(hours):
    """ Return free hours for parking"""
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours-FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee

def is_valid_code(code):
    """ Retun len code len (8,9,13,14)"""
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LIN:
        return False
    if " " in code:
        return False
    return True

def members_discount(visits):
    if visits <=6:
        return 0
    if visits <10:
        return 0
    if visits > 10:
        return 0
