import requests

def get_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            users = response.json()
            
            print("--- Users from cities starting with 'S' ---")
            
            count = 0
            for user in users:
                city = user['address']['city']
                
                if city.startswith('S'):
                    count = count + 1
                    
                    print(f"\nUser {count}:")
                    print(f"Name: {user['name']}")
                    print(f"Username: {user['username']}")
                    print(f"Email: {user['email']}")
                    print(f"City: {city}")
            
            if count == 0:
                print("\nNo users found with a city starting with 'S'.")
                
        else:
            print(f"Failed to get data. Status code: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
if __name__ == "__main__":
    get_users()