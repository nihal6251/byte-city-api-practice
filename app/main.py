from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware 

app = FastAPI()
app.middleware("http")(timing_middleware)
app.include_router(issues_router)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], allow_credentials=True)


@app.exception_handler(RequestValidationError)
async def invalid_input_response(_request: Request, _error: RequestValidationError):
    return JSONResponse(status_code=400, content={"error": "INVALID_INPUT"})


# items = {
#     "item1": {"name": "Item One", "price": 10.0},
#     "item2": {"name": "Item Two", "price": 20.0},
#     "item3": {"name": "Item Three", "price": 30.0},
# }

@app.get("/health")
def health_check():
    return {"status": "ok"}


# @app.get("/items/{item_id}")
# async def  read_item(item_id: str):
#     if item_id in items:
#         return items[item_id]
#     else:
#         return {"error": "Item not found"}
    

# @app.post("/items/")
# async def create_item(item : dict):
#     item_id = f"item{len(items) + 1}"
#     items[item_id] = item
#     return {"item_id": item_id, "item": item}
