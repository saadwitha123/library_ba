from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from supabase import create_client

db_url = "https://nbgvyjdxpwigruopvvpq.supabase.co"
db_key = "sb_publishable_Hc56MsRsprkw0RU7GjSdzQ_QARj6zbl"

db = create_client(db_url, db_key)

app = FastAPI()


@app.post('/add/books')
async def add_books(request: Request):
    data = await request.json()
    db.table('library_books').insert(data).execute()
    return {"message":"successfull"}


@app.get('/users')
def get_all_users():
    result = db.table("users").select('*').execute()
    data = result.data
    print(data)
    if data:
        return JSONResponse(data)


@app.get('/book_id')
def get_book_id(book_id):
    result = db.table('library_books').select('*').eq('book_id', book_id).execute()
    data = result.data
    if data:
        return JSONResponse(data)
    

@app.get('/issue_date')
def get_issue_date(issue_date):
    result = db.table('users').select('*').eq('issue_date', issue_date).execute()
    data = result.data
    if data:
       return JSONResponse(data)


@app.get('/collect_date')
def get_collect_data(collect_date):
    result = db.table('users').select('*').eq('collect_date', collect_date).execute()
    data = result.data
    if data:
        return JSONResponse(data)
    


@app.get('/book_id/{book_id}')
def get_book_id(book_id):
    result = db.table('library_books').select('*').eq('book_id', book_id).execute()
    data = result.data
    if data:
        return JSONResponse(data)



@app.put('/update/{user_name}')
async def update_name(request:Request, user_name):
    data = await request.json()
    result = db.table('users').update(data).eq('user_name', user_name).execute()
    data = result.data
    if data:
        return JSONResponse(data)

@app.delete('/book/{book_id}')
def delete_book_id(book_id):
    result = db.table('library_books').delete().eq('book_id', book_id).execute()
    return "deleted successfully"