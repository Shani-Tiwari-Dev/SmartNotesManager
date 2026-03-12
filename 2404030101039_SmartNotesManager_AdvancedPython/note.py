class Note:
    def __init__(self, title, content, tags=[], encrypted=False):
        self.title = title
        self.content = content
        self.tags = tags          # list of strings
        self.encrypted = encrypted

    def to_dict(self):
        return {
            "title": self.title,
            "content": self.content,
            "tags": self.tags,
            "encrypted": self.encrypted
        }

    @staticmethod
    def from_dict(data):
        return Note(
            data["title"],
            data["content"],
            data["tags"],
            data["encrypted"]
        )