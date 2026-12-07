#Leon Truong, 12/6/2026, Assignment 9.2
#api introduction test


import requests
import json

#from tutorial
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


response = requests.get("https://catfact.ninja/fact") 

# Test the connection
print("Status Code:", response.status_code)

# Print the raw response
print("\nRaw API Response:")
print(response.text)

# Print the formatted response
print("\nFormatted API Response:")
jprint(response.json())
