import redis 
from django.conf import settings


r = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=settings.REDIS_DB)

BANNED_WORDS = [
    # Spam/Scam related
    'spam', 'scam', 'virus', 'hack', 'phishing', 'fraud',
    
    # Inappropriate content markers
    'explicit', 'nsfw', 'offensive',
    
    # Misleading content
    'fake', 'hoax', 'clickbait',
    
    # Harmful behavior
    'abuse', 'harassment', 'threat',
    
    # Unwanted promotion
    'advertisement', 'promo', 'spam_link'
]

def moderate_content(text):
    reasons = []
    cleaned = text.strip()
    lowered = cleaned.lower()

        #Banned words
    for word in BANNED_WORDS:
        if word in lowered:
            reasons.append(f"Contains banned word: {word}")
            
    #Excessive uppercase
    if cleaned.isupper():
        reasons.append("Excessive use of uppercase letters(shouting)")
        
    #Repeated punctuation
    if cleaned.count("!!!") > 0 or cleaned.count("???") > 1:
        reasons.append("Excessive repeated punctuation or possible spam")
        
    #External links
    if lowered.startswith("http") or "www." in lowered:
        reasons.append("Contains external link")
        
    return reasons

def cache_flag(post_id, content, reasons):
    r.set(f"flagged_post:{post_id}", f"Content: {content} | Reasons: {', '.join(reasons)}")
    return True