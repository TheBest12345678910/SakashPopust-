import generator
import requests
import csv


def register_account():
    url = "https://sakashmk.com/auth/customer/register"
    payload = generator.get_payload()

    headers = {
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }

    response = requests.post(url, json=payload, headers=headers)

    print('Response JSON:', response.json())
    if response.status_code == 201:
        with open("accounts.csv", 'a', newline='', encoding='utf-8') as file:
            fieldnames = payload.keys()  # Uses the keys from the first dict as headers
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writerow(payload)        

        return (payload['phone_num'], payload['password'])

    return (None, None)
    