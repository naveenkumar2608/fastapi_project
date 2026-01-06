from fastapi import Request
from jose import jwt
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import RequestLog
from .auth import SECRET_KEY, ALGORITHM

async def logging_middleware(request: Request, call_next):
    response = await call_next(request)

    auth = request.headers.get("Authorization")
    if auth and auth.startswith("Bearer "):
        token = auth.split(" ")[1]
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("sub")

            db: Session = SessionLocal()
            log = RequestLog(
                user_id=user_id,
                method=request.method,
                path=request.url.path,
                status_code=response.status_code
            )
            db.add(log)
            db.commit()
            db.close()
        except:
            pass

    return response
