from fastapi import FastAPI,HTTPException,status
from typing import Any
from scalar_fastapi import get_scalar_api_reference

app =FastAPI()
shipments = {
    101: {
        "shipment_id": 101,
        "weight": 1.4,
        "status": "delivered",
        "content": "Wood"
    }


}
@app.get("/shipment")
def read_shipment(id:int) -> dict[str,Any]:
    
    # return {"shipment_id": id,
    #         "weight":1.4,
    #         "status":"delivered",
    #         "content":"Wood"}
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Given Id doesn't exist"
        )
    return shipments[id]

@app.get("/scalar",include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar APi"
    )      
