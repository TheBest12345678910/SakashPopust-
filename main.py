import time
import random
from register_account import register_account
from login_account import login_account_and_save_coupon


def main():
    while True:
        phone_number, password = register_account()

        if phone_number is not None and password is not None:
            login_account_and_save_coupon(phone_number, password)
        
        sleep_seconds = 1
        # print("Sleeping for:", sleep_seconds, "seconds.")
        time.sleep(sleep_seconds)

main()