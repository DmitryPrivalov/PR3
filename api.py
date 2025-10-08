from fastapi import FastAPI

# Создаем экземпляр приложения FastAPI
app = FastAPI()

# Создаем маршрут для корневой страницы
@app.get("/")
async def welcome() -> dict:
    return {"message": "Hello World"}