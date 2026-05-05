from enum import Enum


class EnvelopeTemplate(str, Enum):
    SOAP_ENVELOPE_JSON_TEMPLATE = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
<soap:Body>
    <{operation} xmlns="nddprint.com/api/">
    <properties>{properties}
    </properties>  
    </{operation}>
</soap:Body>
</soap:Envelope>"""
    SOAP_ENVELOPE_TEMPLATE = """<?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
    <soap:Body>
        <{operation} xmlns="nddprint.com/api/">
            <dealerName>{dealer_name}</dealerName>
            <dealerUserEmail>{dealer_email}</dealerUserEmail>
            <dealerUserPassword>{dealer_password}</dealerUserPassword>
            {additional_fields}
        </{operation}>
    </soap:Body>
    </soap:Envelope>"""

    SOAP_ENVELOPE_SUPPLIERDEMANDS_TEMPLATE = """<?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
    <soap:Body>
        <{operation} xmlns="nddprint.com/api/">
            <supplierID>{supplier_id}</supplierID>
            <supplierUserEmail>{supplier_email}</supplierUserEmail>
            <supplierUserPassword>{supplier_password}</supplierUserPassword>
            {additional_fields}
        </{operation}>
    </soap:Body>
    </soap:Envelope>"""