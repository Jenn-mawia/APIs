import requests

# make a request to Github's API
response = requests.get('https://api.github.com/users/octocat')

# check if request was successful
print(f"Status Code: {response.status_code}")

# get JSON data 
user_data = response.json()

# print some information
print(f"User: {user_data['name']}")
print(f"Username: {user_data['login']}")
print(f"Public Repos: {user_data['public_repos']}")
print(f"Followers: {user_data['followers']}")
print(f"Bio: {user_data['bio']}")

print("...............................................")

# trying different usernames
usernames = ['torvalds', 'gvanrossum', 'mojombo']

for username in usernames:
    response = requests.get(f'https://api.github.com/users/{username}')
    if response.status_code == 200:
        user = response.json()
        print(f"{user['name']} has {user['public_repos']} public repositories")


print("...............................................")


# TESTING MORE APIs THAT DON'T REQUIRE AUTHENTICATION
         
# Random dog images
response = requests.get('https://dog.ceo/api/breeds/image/random')
print(response.json())

# Random advice
response = requests.get('https://api.adviceslip.com/advice')
print(response.json())

# Current ISS location
response = requests.get('http://api.open-notify.org/iss-now.json')
print(response.json())
