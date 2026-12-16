from fastapi import FastAPI
app=FastAPI(title='TheKre8tive')
@app.get('/api/health')
def h(): return {'status':'ok','node':'TheKre8tive'}
