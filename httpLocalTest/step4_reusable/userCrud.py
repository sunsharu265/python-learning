
class UserCRUD:
    """CRUD for users. Uses an in-memory list of dicts as the database."""
    def __init__(self):
        self.users = []
        self.next_id = 1

    def validate(self, user):
        """Return None if valid, else an error message."""
        if not isinstance(user, dict):
            return "User must be a JSON object"
        if "name" not in user or not isinstance(user["name"], str):
            return "User must have a string 'name'"
        return None

    def create(self, user):
        """Add a new user. Return the new user with its id."""
        user["id"] = self.next_id
        self.next_id += 1
        self.users.append(user)
        return user

    def read_all(self):
        """Return a list of all users."""
        return self.users

    def read_one(self, user_id):
        """Return the user with the given id, or None if not found."""
        for user in self.users:
            if user["id"] == user_id:
                return user
        return None

    def update(self, user_id, new_user):
        """Update the user with the given id. Return the updated user or None if not found."""
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                new_user["id"] = user_id
                self.users[i] = new_user
                return new_user
        return None

    def delete(self, user_id):
        """Delete the user with the given id. Return the deleted user or None if not found."""
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                return self.users.pop(i)
        return None