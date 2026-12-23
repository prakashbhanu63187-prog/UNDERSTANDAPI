from fastapi import FastAPI
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
fruit_dictionary = {
    "1": "apple",
    "2": "banana",
    "3": "mango",
    }


@app.get("/dictionary/")
def read_dictionary():
    return fruit_dictionary
@app.post("/data/")
async def create_data(request: Request):
    item = await request.json()
    print(item)
    id =str(len(fruit_dictionary)+1)
    fruit_dictionary[id] = item["item"]
    return  fruit_dictionary

