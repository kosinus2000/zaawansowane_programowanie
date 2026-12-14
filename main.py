import magazine.Product
from fastapi import FastAPI
from API import hello_world, movies

app = FastAPI()
app.include_router(hello_world.router)
app.include_router(movies.router)
