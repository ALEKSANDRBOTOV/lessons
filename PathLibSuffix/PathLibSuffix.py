
from pathlib import PurePosixPath


def classify_upload(filename):
    """Определяет тип вложения по расширению файла."""
    if (PurePosixPath(filename).suffix).lower() in (".jpg", ".jpeg", ".png", ".gif", ".webp"):
        return "image"
    elif (PurePosixPath(filename).suffix).lower() in (".pdf", ".docx", ".txt"):
        return "document"
    elif (PurePosixPath(filename).suffix).lower() in (".zip", ".gz", ".rar"):
        return "archive"
    else:
        return "other"


# Пример использования:
# classify_upload("photo.JPG")  # "image"