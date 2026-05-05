"""Available operations/methods for NDD Print WebServices"""
from enum import Enum


class Operation(str, Enum):
    """All available SOAP operations grouped by service"""
    
    # GeneralData2 Operations
    GET_PRINTERS = "GetPrinters"
    GET_DEALER_ACCOUNTS = "GetDealerAccounts"
    GET_SITES = "GetSites"
    GET_ENTERPRISES = "GetEnterprises"
    GET_SUPPLY_MODELS = "GetSupplyModels"
    GET_DEALER_STOCKS = "GetDealerStocks"
    GET_COLORS = "GetColors"
    GET_STOCK_GROUPS = "GetStockGroups"
    GET_STOCKS_FROM_SUPPLIERS = "GetStocksFromSuppliers"
    GET_BRANDS = "GetBrands"
    GET_COUNTERS = "GetPlainCountersData"
    GET_PRINTERS_SLOTS = "GetPrintersSlots"
    GET_COMPATIBLE_SUPPLY_MODELS_FROM_SLOT = "GetCompatibleSupplyModelsFromSlot"
    GET_TOTAL_STOCK_ITEMS_AVAILABLE = "GetTotalStockItemsAvailable"
    GET_STOCKS_RESPONSIBLES = "GetStocksResponsibles"
    SET_STOCKS_RESPONSIBLE = "SetStocksResponsible"
    REMOVE_STOCKS_RESPONSIBLE = "RemoveStocksResponsible"
    GET_WARNING_INFO = "GetWarningInfo"
    GET_SUPPLY_SUB_FUNCTION_TYPES = "GetSupplySubFunctionTypes"
    GET_REPLENISHMENTS = "GetReplenishments"
    
    # OnDemandData Operations
    GET_SUPRIMENTOS = "GetSuprimentos"
    
    # EventsData Operations
    GET_PRINTERS_EVENTS = "GetPrintersEvents"
    GET_SYSTEM_EVENTS = "GetSystemEvents"
    
    # SupplierOrdersData Operations
    GET_ACTIVE_SHIPMENTS_FOR_SUPPLIER = "GetActiveShipmentsForSupplier"
    GET_SUPPLY_DEMANDS = "GetSupplyDemands"
    GET_INTEGRATION_SUPPLY_DEMANDS = "GetIntegrationSupplyDemands"
    GENERATE_SUPPLIER_ORDER = "GenerateSupplierOrder"
    GET_ITEMS_FROM_IMPUT_SHIPMENT = "GetItemsFromInputShipment"
    GET_ACTIVE_SHIPMENTS = "GetActiveShipmentsForSupplier"


class OperationService(Enum):
    """Mapping operations to their services"""
    
    # GeneralData2
    GET_PRINTERS = "GeneralData2"
    GET_DEALER_ACCOUNTS = "GeneralData2"
    GET_SITES = "GeneralData2"
    GET_ENTERPRISES = "GeneralData2"
    GET_SUPPLY_MODELS = "GeneralData2"
    GET_DEALER_STOCKS = "GeneralData2"
    GET_COLORS = "GeneralData2"
    GET_STOCKS_FROM_SUPPLIERS = "GeneralData2"
    GET_BRANDS = "GeneralData2"
    GET_COMPATIBLE_SUPPLY_MODELS_FROM_SLOT = "GeneralData2"
    GET_PRINTERS_SLOTS = "GeneralData2"
    GET_TOTAL_STOCK_ITEMS_AVAILABLE = "GeneralData2"
    SET_STOCKS_RESPONSIBLE = "GeneralData2"
    REMOVE_STOCKS_RESPONSIBLE = "GeneralData2"
    GET_WARNING_INFO = "GeneralData2"
    GET_SUPPLY_SUB_FUNCTION_TYPES = "GeneralData2"
    
    # OnDemandData
    GET_SUPRIMENTOS = "OnDemandData"
    
    # EventsData
    GET_PRINTERS_EVENTS = "EventsData"
    GET_SYSTEM_EVENTS = "EventsData"
    
    # SupplierOrdersData
    GET_ACTIVE_SHIPMENTS_FOR_SUPPLIER = "SupplierOrdersData"
