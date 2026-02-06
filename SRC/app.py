from fastapi import FastAPI, HTTPException
app = FastAPI()
posts = {1 : {"title": "qwerty26 mith", "content": "love u al", "published": True}, 
2: {"title": "qwerty26 mith", "content": "evol u al", "published": True}} 

@app.get("/posts")
def get_all_posts():
    return posts

@app.get("/posts/{id}")
def get_post_by_id(id: int):
    if id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return posts[id]

    