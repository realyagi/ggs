import os

def set_title(title):
    try:
        os.system(f"title {title}")
    except:
        pass
