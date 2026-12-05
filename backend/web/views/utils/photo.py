import os

from backend import settings


def remove_old_photo(photo):
    if photo and photo.name != 'user/photos/default.png':
        old_path = settings.MEDIA_ROOT / photo.name
        if old_path.exists():
            os.remove(old_path)