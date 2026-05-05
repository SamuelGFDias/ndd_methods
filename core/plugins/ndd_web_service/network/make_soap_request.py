from ..constants import Operation, ServiceHost, EnvelopeTemplate
from ..models import Credentials


def build_json_soap_payload(operation: str, credentials: Credentials, **kwargs) -> str:
    """Build and format SOAP payload"""
    properties = {
        "DealerName": credentials.dealer,
        "DealerUserEmail": credentials.email,
        "DealerUserPassword": credentials.password,
        **{k.replace("_", ""): v for k, v in kwargs.items() if v is not None}
    }
    
    properties_items = []
    for k, v in properties.items():
        if v is not None:
            if isinstance(v, int):
                properties_items.append(f'"{k}": {v}')
            else:
                properties_items.append(f'"{k}": "{v}"')
    
    properties_json = "{" + ",".join(properties_items) + "}"
    
    payload = EnvelopeTemplate.SOAP_ENVELOPE_JSON_TEMPLATE.format(operation=operation, properties=properties_json)
    return payload.replace("\n", "").replace("  ", "")

def build_soap_payload(operation: str, credentials: Credentials, is_demands: bool, **kwargs) -> str:
    """Build and format SOAP payload"""
    
    additional_fields = []
    for k, v in kwargs.items():
        if v is not None:
            additional_fields.append(f'<{k}>{v}</{k}>')

    if is_demands:
        if credentials.supplier_id is None:
            raise ValueError("Supplier ID must be provided for demands operations")
        
        payload = EnvelopeTemplate.SOAP_ENVELOPE_SUPPLIERDEMANDS_TEMPLATE.format(
            operation=operation,
            supplier_id=credentials.supplier_id,
            supplier_email=credentials.email,
            supplier_password=credentials.password,
            additional_fields="".join(additional_fields)
        )
    else:
        payload = EnvelopeTemplate.SOAP_ENVELOPE_TEMPLATE.format(
            operation=operation,
            dealer_name=credentials.dealer,
            dealer_email=credentials.email,
            dealer_password=credentials.password,
            additional_fields="".join(additional_fields)
                                    )
    return payload.replace("\n", "").replace("  ", "")

def get_headers(operation: Operation) -> dict[str, str]:
    """Build request headers"""
    return {
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": f"nddprint.com/api/{operation.value}",
        "Host": ServiceHost.GENERAL_DATA.value,
    }