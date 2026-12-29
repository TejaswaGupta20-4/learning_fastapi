from fastapi import APIRouter , Cookie

router=APIRouter()

@router.get("/ck")
def getck(this_is_a_cokkie_being_set: str = Cookie(None)):
    return {
        "the value is ":this_is_a_cokkie_being_set
    }