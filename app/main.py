from fastapi import FastAPI

app = FastAPI(title="testRepo")


@app.get("/health")
def health():
    return {"ok": True}
