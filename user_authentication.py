# track total number of users registered in the system
class User:
    total_users = 0  # Class variable to keep track of total users

    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.total_users += 1  # Increment total_users each time a new user is registered

    @classmethod
    def get_total_users(cls):
        # Class method to return total users
        return f" Total number of registered users: {cls.total_users}"


print(User.get_total_users())  # Print total users before registering any users
user1 = User("ian koech", "ian@koech.com")  # Create first user instance
user2 = User("jane doe", "jane@gmail.com")  # Create second user instance
print(User.get_total_users())  # Print total users after registering two users
user3 = User("john smith", "john@smith.com")  # Create third user instance
# Print total users after registering three users
print(User.get_total_users())
