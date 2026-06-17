import requests

user_name = input("Enter your username: ")


def search_username(user_name: str):
    response = requests.get(f"https://api.github.com/users/{user_name}")
    return response


response = search_username(user_name)

if response.status_code == 200:
    data_dict = response.json()

    if (data_dict["bio"]) == None:
        print("No bio available")

    else:
        print(data_dict["bio"])

    if (data_dict["name"]) == None:
        print(data_dict["login"])

    else:
        print(f"Name: {data_dict['name']}")

    print(f"Public_repos: {data_dict['public_repos']}")
    print(f"Followers: {data_dict['followers']}")

else:
    print("User Not Found!")
