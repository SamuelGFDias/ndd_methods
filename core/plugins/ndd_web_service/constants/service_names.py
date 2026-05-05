"""Service names and endpoints for NDD Print API"""
from enum import Enum
from typing import Dict


class ServiceName(str, Enum):
    """Available NDD Print services"""
    
    GENERAL_DATA2 = "GeneralData2"
    COUNTERS_DATA = "CountersData"
    ONDEMAND_DATA = "OnDemandData"
    EVENTS_DATA = "EventsData"
    SUPPLIER_ORDERS = "SupplierOrdersData"


class ServiceHost(str, Enum):
    """HTTP Host headers for each service"""
    
    COUNTERS_DATA = "api-counters.nddprint.com"
    GENERAL_DATA = "api-general.nddprint.com"
    ONDEMAND_DATA = "api-general.nddprint.com"
    EVENTS_DATA = "api-events.nddprint.com"
    SUPPLIER_ORDERS = "api-supplierorders.nddprint.com"


class ServiceEndpoint(str, Enum):
    """Service endpoint URLs and their hosts"""
    
    # General endpoints
    GENERAL_DATA = "https://api-general.nddprint.com/GeneralWS/GeneralData.asmx"
    GENERAL_DATA2 = "https://api-general.nddprint.com/GeneralWS/GeneralData2.asmx"

    COUNTERS_DATA = "https://api-counters.nddprint.com/CountersWS/CountersData.asmx"
    # On-demand endpoint
    ONDEMAND_DATA = "https://api-general.nddprint.com/OnDemandWS/OnDemandData.asmx"
    
    # Events endpoint
    EVENTS_DATA = "https://api-events.nddprint.com/EventsWS/EventsData.asmx"
    
    # Supplier orders endpoint
    SUPPLIER_ORDERS = "https://api-supplierorders.nddprint.com/SupplierOrdersWS/SupplierOrdersData.asmx"


class ServiceHostMapping:
    """Mapping between service names/operations and their host headers"""
    
    # Maps service name to host
    SERVICE_HOSTS: Dict[ServiceName, ServiceHost] = {
        ServiceName.GENERAL_DATA2: ServiceHost.GENERAL_DATA,
        ServiceName.COUNTERS_DATA: ServiceHost.COUNTERS_DATA,
        ServiceName.ONDEMAND_DATA: ServiceHost.ONDEMAND_DATA,
        ServiceName.EVENTS_DATA: ServiceHost.EVENTS_DATA,
        ServiceName.SUPPLIER_ORDERS: ServiceHost.SUPPLIER_ORDERS,
    }
    
    # Maps service name to endpoint URL
    SERVICE_ENDPOINTS: Dict[ServiceName, ServiceEndpoint] = {
        ServiceName.GENERAL_DATA2: ServiceEndpoint.GENERAL_DATA2,
        ServiceName.COUNTERS_DATA: ServiceEndpoint.COUNTERS_DATA,
        ServiceName.ONDEMAND_DATA: ServiceEndpoint.ONDEMAND_DATA,
        ServiceName.EVENTS_DATA: ServiceEndpoint.EVENTS_DATA,
        ServiceName.SUPPLIER_ORDERS: ServiceEndpoint.SUPPLIER_ORDERS,
    }
    
    @staticmethod
    def get_host_for_service(service: ServiceName) -> ServiceHost:
        """Get the Host header value for a given service"""
        return ServiceHostMapping.SERVICE_HOSTS.get(service, ServiceHost.GENERAL_DATA)
    
    @staticmethod
    def get_endpoint_for_service(service: ServiceName) -> ServiceEndpoint:
        """Get the endpoint URL for a given service"""
        return ServiceHostMapping.SERVICE_ENDPOINTS.get(service, ServiceEndpoint.GENERAL_DATA)


class SoapNamespace(str, Enum):
    """SOAP namespaces used in NDD Print API"""
    
    API_NAMESPACE = "nddprint.com/api/"
    SOAP_ENVELOPE = "http://schemas.xmlsoap.org/soap/envelope/"
    XSI_NAMESPACE = "http://www.w3.org/2001/XMLSchema-instance"
    XSD_NAMESPACE = "http://www.w3.org/2001/XMLSchema"
