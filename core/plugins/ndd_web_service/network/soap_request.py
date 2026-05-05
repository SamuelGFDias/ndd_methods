
import logging

import httpx
from core.plugins.ndd_web_service.constants.operations import Operation
from core.plugins.ndd_web_service.constants.service_names import ServiceHostMapping, ServiceName
from core.plugins.ndd_web_service.models.credentials import Credentials
from core.plugins.ndd_web_service.network.make_soap_request import build_json_soap_payload, build_soap_payload, get_headers
from core.plugins.ndd_web_service.utils.xml_parser_utils import parse_soap_fault, parse_xml_response

class SOAPRequest:
    def __init__(self, client: httpx.AsyncClient, credentials: Credentials, logger: logging.Logger):
        self.client = client
        self.credentials = credentials
        self.logger = logger

    async def make_soap_request(
        self,
        operation: Operation,
        service_name: str = ServiceName.GENERAL_DATA2,
        is_demands: bool = False,
        payload_builder: str = "json",
        **params
    ) -> list[dict]:
        """Make SOAP request and handle errors"""
        try:
            if payload_builder == "json":
                payload = build_json_soap_payload(operation.value, self.credentials, **params)
            else:
                payload = build_soap_payload(operation.value, self.credentials, is_demands=is_demands, **params)
                
            headers = get_headers(operation)
            url = ServiceHostMapping.get_endpoint_for_service(service_name).value
            response = await self.client.post(url, content=payload, headers=headers)
            
            if response.status_code != 200:
                fault = parse_soap_fault(response.text)
                if fault:
                    raise httpx.HTTPStatusError(
                        f"SOAP Fault: {fault.get('Faultcode')} - {fault.get('FaultString')}",
                        request=response.request,
                        response=response
                    )
                    
                raise httpx.HTTPStatusError(
                    f"API Error: {response.status_code}",
                    request=response.request,
                    response=response
                ) from e
            
            return parse_xml_response(response.text)
        except httpx.HTTPStatusError as e:
            raise
        except Exception as e:
            self.logger.error(f"Failed {operation.value}: {str(e)}")
            raise