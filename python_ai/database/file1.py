from fastapi import FastAPI, UploadFile, File 
app = FastAPI()
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    return {
        "filename": file.filename,
        "content_type": file.content_type
    }

@app.post("/upload")
async def upload(file: UploadFile = File(...)):

    contents = await file.read()

    return {
        "filename": file.filename,
        "size": len(contents)
    }