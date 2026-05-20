from fastapi import FastAPI
import uvicorn
import ccxt

app = FastAPI()

@app.post("/webhook")
async def webhook():
    return {"status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
  
