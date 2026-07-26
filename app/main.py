from fastapi import FastAPI

app = FastAPI(
    title="Multicloud Edge  -- AWS Networking service",
    description = "Microservice for provisioning AWS Networking resources via pulumi automation API" ,
    version="0.1.0"
)

@app.get("/health", tags=["health"])
async def health():
    return {"status": "ok", "service": "aws-networking"}