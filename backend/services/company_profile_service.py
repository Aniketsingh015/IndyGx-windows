from database import get_session
from repository import (
    company_repository,
    company_secondary_repository,
    competitive_intelligence_repository,
    contact_information_repository,
    digital_presence_brand_repository,
    financials_funding_repository,
    indygx_assessment_repository,
    patnerships_ecosystem_repository,

)

class CompanyProfileService:

    @staticmethod
    def upsert_full_profile(company_id: int, payload: dict):
        with get_session() as session:
            try:
                company_repository.upsert(
                    company_id, payload["primary"], session
                )

                company_secondary_repository.upsert(
                    company_id, payload.get("secondary", {}), session
                )

                competitive_intelligence_repository.upsert(
                    company_id, payload.get("competitive_intelligence", {}),
                    session
                )

                contact_information_repository.upsert(
                    company_id, payload.get("contact_information", {}),
                    session
                )

                digital_presence_brand_repository.upsert(
                    company_id, payload.get("digital_presence_brand", {}),
                    session
                )


                financials_funding_repository.upsert(
                    company_id, payload.get("financials_funding", {}),
                    session
                )

                indygx_assessment_repository.upsert(
                    company_id, payload.get("indygx_assessment", {}),
                    session
                )

                patnerships_ecosystem_repository.upsert(
                    company_id, payload.get(" patnerships_ecosystem", {}),
                    session
                )

                session.commit()
            except:
                session.rollback()
                raise
