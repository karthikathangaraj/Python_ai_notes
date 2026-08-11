
from fastapi import FastAPI,Response
from fastapi.responses import HTMLResponse
app=FastAPI()
 
@app.get("/")
def meth1():
    return "welcome to Api-Fast"

@app.get("/d1")
def meth1():
    return {"msg":"first code"}
@app.get("/num")
def meth2():
    return [10,20,30]

@app.get("/num1")
def meth2():
    return 100


@app.get("/text")
def test():
    h1="<h1> hi HTML </h1>"
    return Response(content=h1, media_type="text/html")
@app.get("/hello",response_class=HTMLResponse)
def home():
   html_content = """
    <html>
        <head>
            <title>Simple FastAPI Page</title>
        </head>
        <body>
            <h1>Welcome to FastAPI!</h1>
            <p>This is a simple HTML page served by FastAPI.</p>
        </body>
    </html>
    """
   return html_content
   
