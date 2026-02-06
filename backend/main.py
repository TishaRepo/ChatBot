from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import json

app = FastAPI(title="Recipe Assistant API")

class Query(BaseModel):
    ingredients: str

OLLAMA_URL = "http://localhost:11434/api/generate"
# Using base llama3.2 as requested to skip fine-tuning
MODEL_NAME = "llama3.2" 

@app.post("/recipe")
async def get_recipe(query: Query):
    prompt = f"Give me a recipe using these ingredients: {query.ingredients}"
    
    # Try custom model first
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        if response.status_code != 200:
            # Fallback to base model
            payload["model"] = FALLBACK_MODEL
            response = requests.post(OLLAMA_URL, json=payload)
        
        response.raise_for_status()
        result = response.json()
        return {"recipe": result.get("response", "Could not generate recipe.")}
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Ollama server error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
