import re

def clean_text(text):
    """Làm sạch text: bỏ HTML, ký tự đặc biệt, số và viết thường"""
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"[^a-zA-Z]", " ", text)
    text = " ".join(text.lower().split())
    return text
