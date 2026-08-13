import Bai3.access_token as access_token
from datetime import datetime,timezone,timedelta
Key = 'HS256'
ALgo = 'Hung'
def create_access_token(user_id: int):
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=30)
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expire
    }
    return access_token.encode(payload,Key,algorithm=ALgo)
   
