import time
from fastapi import HTTPException, status
from collections import defaultdict

# =======================Variables =======================


AUTH_LIMIT_ATE=5
AUTH_TIME_WINDOW_SECONDS=60  #--> pour limiter les tentatives d'authentification à 5 ttes les 60 secs 


GLOBAL_RATE_LIMIT = 3
GLOBAL_TIME_WINDOW_SECONDS = 60  #--> pour limiter les requêtes d'un utilisateur à 3 ttes les 60 secs 

user_requests = {}
user_requests = defaultdict(list) #--> pour stocker les timestamps des requêtes de chaque utilisateur

def apply_rate_limit(user_id: str):   #--> pour appliquer la limite de requêtes par utilisateur
    current_time = time.time()

    if user_id == "unauthenticated_user":
        rate_limit=GLOBAL_RATE_LIMIT
        time_window = GLOBAL_TIME_WINDOW_SECONDS
    else:
        rate_limit=AUTH_LIMIT_ATE
        time_window =AUTH_TIME_WINDOW_SECONDS


    if user_id in user_requests:
        user_requests[user_id]=[t for t in user_requests[user_id] if t > current_time-time_window]
    else:
        user_requests[user_id] = []
        
    if len(user_requests[user_id])>=rate_limit:
        raise HTTPException(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        detail="Too many requests. Please try again later."
        )
    user_requests[user_id].append(current_time)
    return True

