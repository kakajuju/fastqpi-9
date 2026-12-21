
# uvicorn api:app --reload

from fastapi import FastAPI
from book import book_router

app = FastAPI()

# app.include_router(book_router)

app.include_router(book_router, prefix="/api", tags=["도서"]
)
