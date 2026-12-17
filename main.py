import magazine.Product
from fastapi import FastAPI
from API import endpoints, hello_world

app = FastAPI()
app.include_router(hello_world.router)
app.include_router(endpoints.router)
