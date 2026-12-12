
class UserHistory:
    def __init__(self):
        self.history = {}

    def add_search(self, user_id, word):
        if user_id not in self.history:
            self.history[user_id] = []

        user_searches = self.history[user_id]

        if word in user_searches:
            user_searches.remove(word)

        user_searches.insert(0, word)

        # Keep only the latest 10 searches
        self.history[user_id] = user_searches[:10]

    def get_history(self, user_id):
        return self.history.get(user_id, [])

    def clear_history(self, user_id):
        if user_id in self.history:
            del self.history[user_id]
