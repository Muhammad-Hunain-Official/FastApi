from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

app =FastAPI()
@app.get("/shipment/{id}")
def read_shipment(id) -> dict[str,str|int]:
    return {"shipment_id": id,
            "status":"delivered",
            "content":"Wood"}

@app.get("/scalar",include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar APi"
    )      
