from fastapi import FastAPI
from .api.company_full_profile import router as company_full_profile
from .api.company_secondary_routes import router as company_secondary_router
from .api.competitive_intelligence_routes import router as competitive_intelligence_router
from .api.contact_information_routes import router as contact_information_router
from .api.digital_presence_brand_routes import router as digital_presence_brand_router
from .api.financials_funding_routes import router as financials_funding_router
from .api.indygx_assessment_routes import router as indygx_assessment_router
from .api.patnerships_ecosystem_routes import router as patnerships_ecosystem_router

app = FastAPI(
    title="IndyGX Company Intelligence API",
    version="1.0.0",
)

@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok"}

# Register routers
app.include_router(
    company_full_profile,
    prefix="/companies",
    tags=["companies"]
)
 
# ...
# Rest of the code
app.include_router(
    company_secondary_router,
    prefix="/company-secondary",
    tags=["company-secondary"]
)




app.include_router(
    competitive_intelligence_router,
    prefix="/competitive-intelligence",
    tags=["competitive-intelligence"]
)


app.include_router(
    contact_information_router,
    prefix="/contact-information",
    tags=["contact-information"]
)


app.include_router(
    digital_presence_brand_router,
    prefix="/digital-presence-brand",
    tags=["digital-presence-brand"]
)


app.include_router(
    financials_funding_router,
    prefix="/financials-funding",
    tags=["financials-funding"]
)


app.include_router(
    indygx_assessment_router,
    prefix="/indygx-assessment",
    tags=["indygx-assessment"]
)


app.include_router(
    patnerships_ecosystem_router,
    prefix="/patnerships-ecosystem",
    tags=["patnerships-ecosystem"]
)