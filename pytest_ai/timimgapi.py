# import asyncio
# from fastapi import FastAPI
# import httpx
# app = FastAPI()

# @app.get("/")
# async def home():

#     await asyncio.sleep(5)

#     return {
#         "message": "Completed after 5 seconds"
#     }

# @app.get("/users")
# async def users():

#     async with httpx.AsyncClient() as client:

#         response = await client.get(
#             "https://jsonplaceholder.typicode.com/users"
#         )

#     return response.json()

# from fastapi import FastAPI
# import asyncio

# app = FastAPI()

# @app.get("/timer")
# async def timer():

#     for i in range(5, 0, -1):
#         print(i)
#         await asyncio.sleep(1)

#     print("Time Up!")

#     return {
#         "message": "Timer Finished"
    # }
from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get("/slow")
async def slow():

    print("Slow API Started")

    await asyncio.sleep(10)

    print("Slow API Finished")

    return {
        "message": "Slow API Done"
    }


@app.get("/fast")
async def fast():

    print("Fast API Called")

    return {
        "message": "Fast API Done"
    }