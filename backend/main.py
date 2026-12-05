import os
import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="LogicPacks Deploy sample")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
STARTED = time.time()
VERSION = "v3-ci"


@app.get("/")
def root():
    return {"ok": True, "service": "lp-deploy-sample", "version": VERSION}


@app.get("/api/hello")
def hello(name: str = "Lahore"):
    return {"message": "Salaam, %s!" % name, "version": VERSION, "greeting_from_env": os.environ.get("GREETING", "(unset)"),
            "uptime_s": round(time.time() - STARTED, 1)}


@app.get("/api/visits")
def visits():
    p = os.path.join(os.environ.get("DATA_DIR", "/tmp"), "visits.txt")
    n = int(open(p).read() or 0) + 1 if os.path.exists(p) else 1
    with open(p, "w") as f:
        f.write(str(n))
    return {"visits": n}
