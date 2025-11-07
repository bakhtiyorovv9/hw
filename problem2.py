data = [
    ("user1", 50),
    ("user2", 60),
    ("user1", 40),
    ("user3", 30)
]

data_dict = {}
data_list = []
for users in data:
    user,grade = users
    if data_dict.get(user):
        data_dict[user] =  data_dict.get(user) + grade
    else:
        data_dict[user] = grade
for user,grade in data_dict.items():
    data_list.append((user,grade))
data_list.sort(key=lambda x : x [-1],reverse=True)

userr,gardee = data_list[0]
print(userr)