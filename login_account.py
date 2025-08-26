import requests
import csv


def login_account_and_save_coupon(phone_num, password):
    url = "https://sakashmk.com/auth/customer/login"

    payload = {
        "phone_num" : phone_num,
        "password" : password
    }

    headers = {
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }

    response = requests.post(url, json=payload, headers=headers)


    generate_coupon_url = "https://sakashmk.com/api/customers/generate-welcome-coupon"

    coupon_response = requests.post(generate_coupon_url, headers=headers, cookies=response.cookies)



    info_url = "https://sakashmk.com/api/customers/me"

    info_response = requests.get(info_url, cookies=response.cookies)

    info_response.json()['profile']


    with open("accounts_with_coupons.csv", 'a', newline='', encoding='utf-8') as file:
        profile_info = info_response.json()['profile']
        fieldnames = profile_info.keys()  # Uses the keys from the first dict as headers
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writerow(profile_info)
