import re

def detect_language(text):
    text = text.lower()

   
    if re.search(r'[\u0980-\u09FF]', text):
        return "Bangla"

    
    if re.search(r'[\u0400-\u04FF]', text):
        return "Russian"

    german_words = ["ich", "und", "nicht", "lernen", "sprache"]
    if any(word in text.split() for word in german_words):
        return "German"

    
    spanish_words = ["hola", "como", "me", "gusta", "idiomas"]
    if any(word in text.split() for word in spanish_words):
        return "Spanish"

    
    english_words = ["the", "is", "and", "today", "beautiful"]
    if any(word in text.split() for word in english_words):
        return "English"

    
    return "Unknown ❓"
