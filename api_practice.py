# import requests

# url = "https://jsonplaceholder.typicode.com/users/1"

# try:
#     response = requests.get(url, timeout=10)
#     response.raise_for_status() # raises an exception if server returns an unsuccessful HTTP status code (4xx or 5xx).

#     user = response.json()

#     print(f"Name: {user['name']}")
#     print(f"Email: {user['email']}")


# except requests.exceptions.Timeout:
#     print('API request timed out.')

# except requests.exceptions.HTTPError as error:
#     print(f'HTTP Error: {error}')

# except requests.exceptions.RequestException as error:
#     print(f'Request failed: {error}')


# # print(response.status_code)
# # print(response.json())


import requests

url = "https://jsonplaceholder.typicode.com/users/2"

try: 
    response = requests.get(url, timeout=10)
    response.raise_for_status
    if response.status_code == 200:
        user = response.json()

    print(f"Name: {user['name']}")
    print(f"Username: {user['username']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")
    print(f"Company Name: {user['company']['name']}")

except requests.exceptions.Timeout:
    print("API request timed out.")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

except requests.exceptions.RequestException as e:
    print(f"Request Failed: {e}")
