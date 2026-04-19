
print("Directory Brute-Forcer")
import requests
target = input("Enter the target URL: ")
wordlist = input("Enter the path to the wordlist: ")   
cout = 0 
with open(wordlist, 'r') as file:
    for line in file:
        dir = line.strip()
        url = f"{target}/{dir}"
        try:  
            response = requests.get(url)
            if response.status_code == 200:
                print(f"Found: {url}")
                cout += 1
        except:
            pass

print(f"Total directories found: {cout}")