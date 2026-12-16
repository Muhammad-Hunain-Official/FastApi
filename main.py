from fastapi import FastAPI
app =FastAPI()

@app.get("/shipment")
def read_shipment(id:int):
    return {"shipment_id": id,
            "status":"delivered",
            "content":"Wood"}
