from fastapi import APIRouter, HTTPException
from ..repository.digital_presence_brand_repository import DigitalPresenceBrandRepository
from ..schemas.digital_presence_brand import (
    DigitalPresenceBrandCreateUpdate,
    DigitalPresenceBrandRead,
)

router = APIRouter()

@router.get("/{company_id}", response_model=DigitalPresenceBrandRead)
def get_secondary(company_id: int):
    obj = DigitalPresenceBrandRepository.get(company_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return obj

@router.put("/{company_id}", response_model=DigitalPresenceBrandRead)
def upsert_secondary(
    company_id: int,
    payload: DigitalPresenceBrandCreateUpdate
):
    return DigitalPresenceBrandRepository.upsert(
        company_id,
        payload.model_dump(exclude_unset=True)
    )

@router.delete("/{company_id}")
def delete_secondary(company_id: int):
    ok = DigitalPresenceBrandRepository.delete(company_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Not found")
    return {"deleted": True}
 