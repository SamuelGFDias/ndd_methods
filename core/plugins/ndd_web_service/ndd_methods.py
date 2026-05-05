
from datetime import datetime

from core.plugins.ndd_web_service.constants.operations import Operation
from core.plugins.ndd_web_service.constants.service_names import ServiceName
from core.plugins.ndd_web_service.models.models import Enterprise, ItemShipment, Printer, Shipment, Site, SupplyDemand
from core.plugins.ndd_web_service.network.soap_request import SOAPRequest
from utils.audit import medir_tempo


class NddWebService:
    def __init__(self, soap_service: SOAPRequest):
        self.service = soap_service
        
    @medir_tempo
    async def fetch_printers(self, enterprise_id: int) -> list[Printer]:
        """Fetch printers using the GeneralData2 service"""
        if enterprise_id is None:
            raise ValueError("Enterprise ID must be provided to fetch printers")
        
        response = await self.service.make_soap_request(Operation.GET_PRINTERS, EnterpriseID=enterprise_id, fieldsList="EnterpriseID;EnterpriseName;PrinterDeviceID;SiteID;SiteName;SiteDivisionID;SiteDivisionName;PrinterName;BrandName;ModelName;SerialNumber;AddressName;AddressMac;EnabledBilling;EnabledCounters;IsSuspended;Disconnected;FirmwareVersion")
        return list(map(Printer.from_dict, response))

    @medir_tempo
    async def fetch_enterprises(self) -> list[Enterprise]:
        """Fetch enterprises using the GeneralData2 service"""
        response = await self.service.make_soap_request(Operation.GET_ENTERPRISES, fieldsList="EnterpriseID;EnterpriseName;EnterpriseKey")
        return list(map(Enterprise.from_dict, response))

    @medir_tempo
    async def fetch_stocks(self):
        """Fetch stocks using the GeneralData2 service"""
        return await self.service.make_soap_request(Operation.GET_DEALER_STOCKS, fieldsList="StockID;StockName;StockTypeID;EnterpriseName;Description;ProgDays")

    @medir_tempo
    async def fetch_user_accounts(self):
        """Fetch user accounts using the GeneralData2 service"""
        return await self.service.make_soap_request(Operation.GET_DEALER_ACCOUNTS)

    @medir_tempo
    async def fetch_sites(self, enterprise_id: int, retrieve_address: bool = False) -> list[Site]:
        """Fetch sites using the GeneralData2 service"""
        if enterprise_id is None:
            raise ValueError("Enterprise ID must be provided to fetch sites")

        additional_fields = "EnterpriseID;EnterpriseName;SiteID;SiteName;StockID;StockName"

        if retrieve_address:
            additional_fields += ";AddressCountry;AddressState;AddressCity;AddressStreet;AddressNumber;AddressNeighborhood;AddressPostalCode"
        
        response = await self.service.make_soap_request(Operation.GET_SITES, EnterpriseID=enterprise_id, fieldsList=additional_fields)
        return list(map(Site.from_dict, response))

    @medir_tempo
    async def fetch_items_stock(self, stock_id: int):
        """Fetch stock items using the GeneralData2 service"""
        if stock_id is None:
            raise ValueError("Stock ID must be provided to fetch stock items")
        
        return await self.service.make_soap_request(Operation.GET_TOTAL_STOCK_ITEMS_AVAILABLE, StockID=stock_id)

    @medir_tempo
    async def fetch_stocks_responsibles(self, stock_id: int | None = None, user_account_id: int | None = None) -> list[dict]:
        """Fetch stock responsibles using the GeneralData2 service"""
        return await self.service.make_soap_request(Operation.GET_STOCKS_RESPONSIBLES, StockID=stock_id, UserAccountID=user_account_id)

    @medir_tempo
    async def set_stock_responsible(self, stock_id: int, user_account_id: int, permission_access_id: int):
        """Set stock responsible using the GeneralData2 service"""
        if stock_id is None or user_account_id is None:
            raise ValueError("Stock ID and User Account ID must be provided to set stock responsible")
        
        return await self.service.make_soap_request(Operation.SET_STOCKS_RESPONSIBLE, StockID=stock_id, UserAccountID=user_account_id, PermissionAccessID=permission_access_id)

    @medir_tempo
    async def remove_stock_responsible(self, stock_id: int, user_account_id: int):
        """Remove stock responsible using the GeneralData2 service"""
        if stock_id is None or user_account_id is None:
            raise ValueError("Stock ID and User Account ID must be provided to remove stock responsible")
        
        return await self.service.make_soap_request(Operation.REMOVE_STOCKS_RESPONSIBLE, StockID=stock_id, UserAccountID=user_account_id)

    @medir_tempo
    async def fetch_printers_slots(self, enterprise_id: int | None = None, printer_id: int | None = None):
        """Fetch printer slots using the GeneralData2 service"""
        return await self.service.make_soap_request(Operation.GET_PRINTERS_SLOTS, EnterpriseID=enterprise_id, PrinterDeviceID=printer_id)
    
    @medir_tempo
    async def fetch_stock_groups(self):
        """Fetch stock groups using the GeneralData2 service"""
        return await self.service.make_soap_request(Operation.GET_STOCK_GROUPS)

    @medir_tempo
    async def fetch_counters(self, date: datetime | None = None, serial_number: str | None = None):
        """Fetch counters using the GeneralData2 service"""
        date_start_str = date.strftime("%Y-%m-%d %H:%M:%S") if date else None
        date_end_str = (date + datetime.timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S") if date else None
        
        return await self.service.make_soap_request(Operation.GET_COUNTERS, dateTimeStart=date_start_str, dateTimeEnd=date_end_str, maxLimitDaysEarlier=1, serialNumber=serial_number)

    @medir_tempo
    async def fetch_replenishments(self):
        """Fetch replenishments using the GeneralData2 service"""
        
        return await self.service.make_soap_request(Operation.GET_REPLENISHMENTS, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True)

    @medir_tempo
    async def generate_supplier_order(self, demands_list: list[int]) -> list[dict]:
        """Generate supplier order using the SupplierOrders service"""
        
        return await self.service.make_soap_request(Operation.GENERATE_SUPPLIER_ORDER, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True, suppliesDemandsList=";".join(map(str, demands_list)))

    @medir_tempo
    async def fetch_supply_demands(self) -> list[SupplyDemand]:
        """Fetch supply demands using the SupplierOrders service"""
        fields = "SupplyDemandID;SupplyDemandTypeID;EnterpriseID;EnterpriseName;StockID;StockName;SupplyModelID;DeliveryDays;ExpectedReceivingDate;PrinterDeviceID;UTCCreatedDate;UTCApprovedDate"

        response = await self.service.make_soap_request(Operation.GET_SUPPLY_DEMANDS, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True, fieldsList=fields)
        return list(map(SupplyDemand.from_dict, response))
        

    @medir_tempo
    async def fetch_integration_supply_demands(self):
        """Fetch integration supply demands using the SupplierOrders service"""

        return await self.service.make_soap_request(Operation.GET_INTEGRATION_SUPPLY_DEMANDS, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True)

    @medir_tempo
    async def fetch_shipment_items(self, shipment_id: int) -> list[ItemShipment]:
        """Fetch items shipment using the SupplierOrders service"""
        fields = "ShipmentItemID;ShipmentItemStatusID;SupplyModelID;SupplyModelBrandName;SupplySubFunctionName;PartNumber;Capacity;Description;Quality;InternalCode;StockItemID;SerialNumber;UTCSentDate;UTCReceivedDate;PrinterName;PrinterBrandName;PrinterModel;AddressName;PrinterSerialNumber;SiteName;Department;Location;ContractNumber;AssetNumber;ContactData;LastProductionCounterUsed;LastProductionCounterDate;PrintersResponsibles"

        response = await self.service.make_soap_request(Operation.GET_ITEMS_FROM_IMPUT_SHIPMENT, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True, shipmentID=shipment_id, fieldsList=fields)
        return list(map(ItemShipment.from_dict, response))

    @medir_tempo
    async def fetch_active_shipments(self) -> list[Shipment]:
        """Fetch active shipments using the SupplierOrders service"""
        fields = "ShipmentID;ExpectedDate;ShipmentStatusID;StockID;StockName"

        response = await self.service.make_soap_request(Operation.GET_ACTIVE_SHIPMENTS, payload_builder="xml", service_name=ServiceName.SUPPLIER_ORDERS, is_demands=True, fieldsList=fields)
        return list(map(Shipment.from_dict, response))