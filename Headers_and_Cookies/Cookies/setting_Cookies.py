from fastapi import APIRouter , Response
router = APIRouter()

@router.get("/set_cookie")
def set(response:Response):
    response.set_cookie(
        key="this_is_a_cokkie_being_set",
        value="the_cookie_is_now_set"
    )
    return {
        "we have successfuylly setted the ":"cookie"
    }