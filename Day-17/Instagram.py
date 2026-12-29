class Instagram:
    def __init__(self, user_id, user_name):
        self.id = user_id
        self.name = user_name
        self.followers = 0
        self.following = 0


    def follow(self, user):
        user.followers += 1
        self.following += 1
        

user1 = Instagram("011", "Beena")
user2 = Instagram("012", "Aseem")

# Follows
user2.follow(user1)
print(f"Followers of {user1.name} is : {user1.followers}")
print(f"Following of {user1.name} is : {user1.following}")
print(f"Followers of {user2.name} is : {user2.followers}")
print(f"Following of {user2.name} is : {user2.following}")

    