from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time

app = FastAPI()
# Simulate slow startup
START_TIME = time.time()
STARTUP_DELAY = 20  # seconds


@app.get("/")
def root():
    return {"message": "FastAPI probe test app"}


@app.get("/health/live")
def liveness_probe():
    return JSONResponse(content={"status": "alive"}, status_code=200)
    # to test liveness probe failure, uncomment below line
    # return JSONResponse(content={"status": "dead"}, status_code=500)


@app.get("/health/ready")
def readiness():
    # Pod can be ready immediately, or tie it to startup delay
    # Uncomment below if you want traffic only after startup delay
    if time.time() - START_TIME < STARTUP_DELAY:
        return JSONResponse(content={"status": "not ready"}, status_code=503)
    return JSONResponse(content={"status": "ready"}, status_code=200)


@app.get("/health/startup")
def startup():
    # Return 500 until startup delay passes
    if time.time() - START_TIME < STARTUP_DELAY:
        return JSONResponse(content={"status": "starting"}, status_code=500)
    return JSONResponse(content={"status": "started"}, status_code=200)
