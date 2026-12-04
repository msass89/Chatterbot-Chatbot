from fastapi import APIRouter

router = APIRouter() # defines an instance of an api router object

# defines the endpoints for the router object
@router.get("/test")
def test():
    return {"message": "Chat API funktioniert!"}