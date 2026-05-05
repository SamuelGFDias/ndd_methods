"""
NDD Print WebService Client - Main Application
Example usage of the modular service architecture
"""
import asyncio
import logging
from dotenv import load_dotenv

import httpx

from core.plugins.ndd_web_service.models import Credentials
from core.plugins.ndd_web_service.services import SOAPRequest, NddWebService
from config import Settings
from utils import OutputFormatter


load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)
formatter = OutputFormatter()

async def main():
    config = Settings()
    client: httpx.AsyncClient | None = None
    
    try:
        client = httpx.AsyncClient(timeout=config.TIMEOUT_SECONDS)

        credentials = Credentials(config.DEALER_NAME,
                                  config.DEALER_USER_EMAIL,
                                  config.DEALER_USER_PASSWORD,
                                  user_account_id=config.USER_ACCOUNT_ID,
                                  supplier_id=config.SUPPLIER_ID
                                  )

        try:
            ndd_service = NddWebService(SOAPRequest(client, credentials, logger))

            enterprises = await ndd_service.fetch_enterprises()
            logger.info(formatter.section_title("Enterprises"))

            for enterprise in enterprises:
                logger.info(formatter.item(1, enterprise.__dict__))

           
        except Exception as e:
            logger.error(f"✗ Failed to fetch: {type(e).__name__} {str(e)}")
        
    finally:
        if client:
            await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())
