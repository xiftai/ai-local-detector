from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel, Field, field_validator
import httpx
import os
import json
from typing import Literal

app = FastAPI()

# Configuration from environment variables
LLAMA_CPP_BASE_URL = os.getenv("LLAMA_CPP_BASE_URL", "http://127.0.0.1:8080")
MAX_TEXT_CHARS = int(os.getenv("MAX_TEXT_CHARS", "6000"))

REQUIRED_WARNING = "This is a probabilistic signal, not proof of AI authorship."

class DetectRequest(BaseModel):
    text: str = Field(..., min_length=1)

    @field_validator("text")
    def check_length(cls, v):
        if len(v) > MAX_TEXT_CHARS:
            raise ValueError(f"Text exceeds maximum length of {MAX_TEXT_CHARS} characters")
        return v

class DetectResponse(BaseModel):
    label: Literal["likely_human", "uncertain", "likely_ai"]
    ai_likelihood: float = Field(..., ge=0.0, le=1.0)
    confidence: Literal["low", "medium", "high"]
    reason: str
    warning: str

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.post("/detect", response_model=DetectResponse)
async def detect(request: DetectRequest):
    prompt = f"""You are a cautious AI-likelihood classifier.

Analyze the following text and classify whether it is likely human-written or likely AI-generated.

Return only valid JSON with this exact structure:

{{
  "label": "likely_human | uncertain | likely_ai",
  "ai_likelihood": 0.0,
  "confidence": "low | medium | high",
  "reason": "one short explanation",
  "warning": "{REQUIRED_WARNING}"
}}

Rules:
- Be conservative.
- Short text should usually be uncertain.
- Formal human writing can look AI-generated.
- Do not claim certainty.
- ai_likelihood must be between 0 and 1.
- The warning must be exactly: "{REQUIRED_WARNING}"

Text:
---
{request.text}
---
"""

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{LLAMA_CPP_BASE_URL}/v1/chat/completions",
                json={
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.0
                },
                timeout=30.0
            )
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="llama.cpp service unavailable")

        if response.status_code != 200:
            raise HTTPException(status_code=503, detail=f"llama.cpp returned error: {response.status_code}")

        try:
            data = response.json()
            # Extract content from OpenAI-compatible response
            content_str = data["choices"][0]["message"]["content"]
            # Handle cases where model might wrap JSON in markdown blocks
            if "```json" in content_str:
                content_str = content_str.split("```json")[1].split("```")[0].strip()
            elif "```" in content_str:
                content_str = content_str.split("```")[1].strip()
                
            model_json = json.loads(content_str)
        except (json.JSONDecodeError, KeyError, IndexError) as e:
            raise HTTPException(status_code=502, detail=f"Failed to parse llama.cpp response: {str(e)}")

    # Normalize and validate response
    try:
        # Ensure warning is exactly correct
        model_json["warning"] = REQUIRED_WARNING
        
        # Validate against Pydantic model to ensure schema compliance
        validated_response = DetectResponse(**model_json)
        return validated_response
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Model response normalization failed: {str(e)}")