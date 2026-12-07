import re

def check_bik(value):
    return re.fullmatch(r"[0-9]{9}", value.strip()) is not None

def check_account(value):
    return re.fullmatch(r"[0-9]{20}", value.strip()) is not None
