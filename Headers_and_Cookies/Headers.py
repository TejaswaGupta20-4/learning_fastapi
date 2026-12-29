from fastapi import APIRouter , Header

router=APIRouter()

@router.get("/UA")
def get_ua(user_agent : str = Header(None)):
    return {
        "User-Agent":user_agent
    }