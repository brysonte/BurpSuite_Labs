print("########## The following are the usernames that were attempted during the brute-force attack ##########")
for i in range(150):
    if i % 3:
        print("carlos")
    else:
        print("wiener")


print("########## The following are the passwords that were attempted during the brute-force attack ##########")
with open("password.txt", "r") as f:
    lines = f.readlines()

i = 0
for pwd in lines:
    if i % 3:
        print(pwd.strip('\n'))
    else:
        print("peter")
        print(pwd.strip('\n'))
        i += 1
    i += 1

                        
