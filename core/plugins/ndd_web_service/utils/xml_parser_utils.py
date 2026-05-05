def parse_xml_response(response_text) -> dict:
    import xml.etree.ElementTree as ET
    import json
    
    root = ET.fromstring(response_text)
    envelope = root[0]
    body = envelope[0]
    result_element = body[0]
    
    return json.loads(result_element.text) if result_element.text is not None else {}

def parse_soap_fault(response_text) -> dict:
    import xml.etree.ElementTree as ET
    
    root = ET.fromstring(response_text)
    envelope = root[0]
    body = envelope[0]
    
    if body.tag.endswith("Fault"):
        fault = body
        fault_code = fault.find("faultcode").text if fault.find("faultcode") is not None else "Unknown"
        fault_string = fault.find("faultstring").text if fault.find("faultstring") is not None else "No description"
        return {"FaultCode": fault_code, "FaultString": fault_string}
    
    return {"FaultCode": "None", "FaultString": "No fault detected"}