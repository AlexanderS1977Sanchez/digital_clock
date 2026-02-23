from datetime import datetime


def get_current_time(format_24h=True):
    now = datetime.now()

    if format_24h:
        return now.strftime("%H:%M:%S")
    else:
        return now.strftime("%I:%M:%S %p")


def get_current_date():
    now = datetime.now()
    return now.strftime("%A, %d %B %Y")