from datetime import datetime, timedelta

class Comment:
    def __init__(self, username, text, rating=0):
        self.username = username
        self.text = text
        self.date = datetime.now()
        self.status = 'active'  # active, deleted, displayed
        self.rating = int(rating)

    def __str__(self):
        return f"User: {self.username}, Date: {self.date.strftime('%Y-%m-%d %H:%M')}, Status: {self.status}, Rating: {self.rating}\nComment: {self.text}"

class CommentSystem:
    def __init__(self):
        self.comments = []

    def add_comment(self, username, text, rating=0):
        self.comments.append(Comment(username, text, rating))
        print("Comment added successfully!")

    def edit_comment(self, index, new_text):
        try:
            comment = self.comments[index]
            if comment.status != 'deleted':
                comment.text = new_text
                print("Comment edited successfully!")
            else:
                print("Cannot edit a deleted comment.")
        except IndexError:
            print("Comment not found.")

    def delete_comment(self, index):
        try:
            comment = self.comments[index]
            comment.status = 'deleted'
            print("Comment deleted successfully!")
        except IndexError:
            print("Comment not found.")

    def filter_comments_by_status(self, status):
        filtered = [c for c in self.comments if c.status == status]
        if not filtered:
            print(f"No comments with status '{status}'.")
        for idx, comment in enumerate(filtered, start=1):
            print(f"{idx}. {comment}\n")

    def show_recent_comments(self, days=7):
        threshold = datetime.now() - timedelta(days=days)
        recent = [c for c in self.comments if c.date >= threshold and c.status == 'active']
        if not recent:
            print("No recent comments.")
        for idx, comment in enumerate(recent, start=1):
            print(f"{idx}. {comment}\n")

    def rate_comment(self, index, rating):
        try:
            comment = self.comments[index]
            if 1 <= rating <= 5:
                comment.rating = rating
                print("Comment rated successfully!")
            else:
                print("Rating must be between 1 and 5.")
        except IndexError:
            print("Comment not found.")


if __name__ == "__main__":
    system = CommentSystem()

    while True:
        print("\nComment System Menu")
        print("1. Add new comment")
        print("2. Edit comment")
        print("3. Delete comment")
        print("4. Filter comments by status")
        print("5. Show recent comments (last 7 days)")
        print("6. Rate a comment")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            username = input("Enter username: ")
            text = input("Enter comment text: ")
            system.add_comment(username, text)

        elif choice == '2':
            index = int(input("Enter comment index to edit: ")) - 1
            new_text = input("Enter new comment text: ")
            system.edit_comment(index, new_text)

        elif choice == '3':
            index = int(input("Enter comment index to delete: ")) - 1
            system.delete_comment(index)

        elif choice == '4':
            status = input("Enter status to filter (active/deleted/displayed): ")
            system.filter_comments_by_status(status)

        elif choice == '5':
            system.show_recent_comments()

        elif choice == '6':
            index = int(input("Enter comment index to rate: ")) - 1
            rating = int(input("Enter rating (1-5): "))
            system.rate_comment(index, rating)

        elif choice == '7':
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
