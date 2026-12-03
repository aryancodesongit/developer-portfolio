# Q3: API Script - GitHub API se data lana
import urllib.request
import json

url = "https://api.github.com/users/aryancodesongit"

print("API se data la rahe hai...")
with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())

print("--- GitHub Profile ---")
print(f"Name: {data.get('name')}")
print(f"Username: {data.get('login')}")
print(f"Public Repos: {data.get('public_repos')}")
print(f"Followers: {data.get('followers')}")
print(f"Profile: {data.get('html_url')}")
print("API call successful!")
