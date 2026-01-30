from datetime import datetime, timedelta

def date_in_future(days = None):
    current_date = datetime.now()

    if not isinstance(days, int):
        return current_date.strftime('%d-%m-%Y %H:%M:%S')

    future_date = current_date + timedelta(days=days)
    return future_date.strftime('%d-%m-%Y %H:%M:%S')

if __name__ == '__main__':
    #tests
    print(date_in_future())
    print(date_in_future(2))