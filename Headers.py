from fastapi import FastAPI , Header

app=FastAPI()

@app.get("/UA")
def get_ua(user_agent : str = Header(None)):
    return {
        "User-Agent":user_agent
    }