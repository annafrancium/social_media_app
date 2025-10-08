from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from routes import auth, post, comment, like, admin, guest

load_dotenv()
app = FastAPI()

# CORS settings
origins = [
    "http://localhost:5173",  #Vite frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Authorization"],  # <-- this exposes Authorization header to frontend
)

# Include routers
app.include_router(auth.router)
app.include_router(post.router)
app.include_router(comment.router)
app.include_router(like.router)
app.include_router(admin.router)
app.include_router(guest.router)
