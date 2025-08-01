class user():
    def __init__(self, user_id, user_name):
        self.user_id = user_id
        self.user_name = user_name
        self.followers = 0
        self.following = 0

    def follower(self, user):
        user.followers += 1
        self.following += 1

user_1 = user("001", "Angela")
user_2 = user("002", "Jack")

user_1.follower(user_2)
print(user_1.followers)
print(user_1.following)
print(user_2.followers)
print(user_2.following)