from dataclasses import dataclass
from datetime import datetime, timezone

from core.plugins.ndd_web_service.constants.shipment_status import ShipmentStatus
from core.plugins.ndd_web_service.constants.supply_demand_type import SupplyDemandType
from utils.date_utils import fromutcisoformat


@dataclass(frozen=True)
class Printer:
    enterprise_id: int
    printer_device_id: int
    site_id: int
    site_name: str
    site_division_id: int
    site_division_name: str
    serial_number: str
    model_name: str
    brand_name: str
    address_mac: str
    address_name: str
    is_suspended: bool
    enabled_counters: bool
    firmware_version: str

    @property
    def is_manual(self) -> bool:
        return self.address_mac == 'unknown'

    @property
    def is_monitored(self) -> bool:
        return not self.is_suspended and self.enabled_counters

    @staticmethod
    def from_dict(data: dict) -> 'Printer':
        return Printer(
            enterprise_id=data.get('EnterpriseID'),
            printer_device_id=data.get('PrinterDeviceID'),
            site_id=data.get('SiteID'),
            site_name=data.get('SiteName'),
            site_division_id=data.get('SiteDivisionID'),
            site_division_name=data.get('SiteDivisionName'),
            serial_number=data.get('SerialNumber'),
            model_name=data.get('ModelName'),
            brand_name=data.get('BrandName'),
            address_mac=data.get('AddressMac'),
            address_name=data.get('AddressName'),
            is_suspended=data.get('IsSuspended', False),
            enabled_counters=data.get('EnabledCounters', False),
            firmware_version=data.get('FirmwareVersion')
        )

@dataclass(frozen=True)
class Enterprise:
    enterprise_id: int
    enterprise_name: str
    enterprise_key: str

    @staticmethod
    def from_dict(data: dict) -> 'Enterprise':
        return Enterprise(
            enterprise_id=data.get('EnterpriseID'),
            enterprise_name=data.get('EnterpriseName'),
            enterprise_key=data.get('EnterpriseKey')
        )

@dataclass(frozen=True)
class Address:
    address_country: str
    address_state: str
    address_city: str
    address_street: str
    address_number: str
    address_neighborhood: str
    address_postal_code: str
    address_additional_info: str

    @staticmethod
    def from_dict(data: dict) -> 'Address':
        return Address(
            address_country=data.get('AddressCountry'),
            address_state=data.get('AddressState'),
            address_city=data.get('AddressCity'),
            address_street=data.get('AddressStreet'),
            address_number=data.get('AddressNumber'),
            address_neighborhood=data.get('AddressNeighborhood'),
            address_postal_code=data.get('AddressPostalCode'),
            address_additional_info=data.get('AddressAdditionalInfo'),
        )
        
@dataclass(frozen=True)
class Site:
    site_id: int
    site_name: str
    enterprise_id: int
    enterprise_name: str
    is_default: bool
    stock_id: int
    stock_name: str
    address: Address | None = None

    @staticmethod
    def from_dict(data: dict) -> 'Site':
        address = None
        if 'AddressCountry' in data:
            address = Address.from_dict(data)
        
        return Site(
            site_id=data.get('SiteID'),
            site_name=data.get('SiteName'),
            enterprise_id=data.get('EnterpriseID'),
            enterprise_name=data.get('EnterpriseName'),
            is_default=data.get('IsDefault', False),
            stock_id=data.get('StockID'),
            stock_name=data.get('StockName'),
            address=address
        )


@dataclass(frozen=True)
class SupplyDemand:
    supply_demand_id: int
    supply_demand_type_id: SupplyDemandType
    enterprise_id: int
    enterprise_name: str
    stock_id: int
    stock_name: str
    supply_model_id: int
    delivery_days: int
    expected_receiving_date: datetime | None
    printer_device_id: int
    created_date: datetime | None
    approved_date: datetime | None

    @staticmethod
    def from_dict(data: dict) -> 'SupplyDemand':
        expected_receiving_date = None
        if data.get('ExpectedReceivingDate'):
            expected_receiving_date = fromutcisoformat(data['ExpectedReceivingDate'])
        
        utc_created_date = None
        if data.get('UTCCreatedDate'):
            utc_created_date = fromutcisoformat(data['UTCCreatedDate'])
        
        utc_approved_date = None
        if data.get('UTCApprovedDate'):
            utc_approved_date =fromutcisoformat(data['UTCApprovedDate'])
        
        return SupplyDemand(
            supply_demand_id=data.get('SupplyDemandID'),
            supply_demand_type_id=SupplyDemandType(data.get('SupplyDemandTypeID')),
            enterprise_id=data.get('EnterpriseID'),
            enterprise_name=data.get('EnterpriseName'),
            stock_id=data.get('StockID'),
            stock_name=data.get('StockName'),
            supply_model_id=data.get('SupplyModelID'),
            delivery_days=data.get('DeliveryDays'),
            expected_receiving_date=expected_receiving_date,
            printer_device_id=data.get('PrinterDeviceID'),
            created_date=utc_created_date.astimezone(),
            approved_date=utc_approved_date.astimezone()
        )

@dataclass(frozen=True)
class Shipment:
    shipment_id: int
    expected_date: datetime | None
    shipment_status: ShipmentStatus
    stock_id: int
    stock_name: str

    @staticmethod
    def from_dict(data: dict) -> 'Shipment':
        expected_date = None
        if data.get('ExpectedDate'):
            expected_date = fromutcisoformat(data['ExpectedDate'])
        
        return Shipment(
            shipment_id=data.get('ShipmentID'),
            expected_date=expected_date,
            shipment_status=ShipmentStatus(data.get('ShipmentStatusID')),
            stock_id=data.get('StockID'),
            stock_name=data.get('StockName')
        )

@dataclass(frozen=True)
class ItemShipment:
    shipment_item_id: int
    shipment_item_status_id: int
    supply_model_id: int
    supply_model_brand_name: str
    supply_sub_function_name: str
    part_number: str
    capacity: str
    description: str
    quality: str
    internal_code: str
    stock_item_id: int
    serial_number: str
    sent_date: datetime | None
    received_date: datetime | None
    printer_name: str
    printer_brand_name: str
    printer_model: str
    address_name: str
    printer_serial_number: str
    site_name: str
    department: str
    location: str
    contract_number: str
    asset_number: str
    contact_data: str
    last_production_counter_used: int | None
    last_production_counter_date: datetime | None
    printers_responsibles: list[str]

    @staticmethod
    def from_dict(data: dict) -> 'ItemShipment':
        utc_sent_date = None
        if data.get('UTCSentDate'):
            utc_sent_date = fromutcisoformat(data['UTCSentDate'])
        
        utc_received_date = None
        if data.get('UTCReceivedDate'):
            utc_received_date = fromutcisoformat(data['UTCReceivedDate'])
        
        last_production_counter_date = None
        if data.get('LastProductionCounterDate'):
            last_production_counter_date = fromutcisoformat(data['LastProductionCounterDate'])
        
        printers_responsibles = []
        if data.get('PrintersResponsibles'):
            printers_responsibles = data['PrintersResponsibles'].split(';')
        
        return ItemShipment(
            shipment_item_id=data.get('ShipmentItemID'),
            shipment_item_status_id=data.get('ShipmentItemStatusID'),
            supply_model_id=data.get('SupplyModelID'),
            supply_model_brand_name=data.get('SupplyModelBrandName'),
            supply_sub_function_name=data.get('SupplySubFunctionName'),
            part_number=data.get('PartNumber'),
            capacity=data.get('Capacity'),
            description=data.get('Description'),
            quality=data.get('Quality'),
            internal_code=data.get('InternalCode'),
            stock_item_id=data.get('StockItemID'),
            serial_number=data.get('SerialNumber'),
            sent_date=utc_sent_date.astimezone() if utc_sent_date else None,
            received_date=utc_received_date.astimezone() if utc_received_date else None,
            printer_name=data.get('PrinterName'),
            printer_brand_name=data.get('PrinterBrandName'),
            printer_model=data.get('PrinterModel'),
            address_name=data.get('AddressName'),
            printer_serial_number=data.get('PrinterSerialNumber'),
            site_name=data.get('SiteName'),
            department=data.get('Department'),
            location=data.get('Location'),
            contract_number=data.get('ContractNumber'),
            asset_number=data.get('AssetNumber'),
            contact_data=data.get('ContactData'),
            last_production_counter_used=int(data['LastProductionCounterUsed']) if data.get('LastProductionCounterUsed') else None,
            last_production_counter_date=last_production_counter_date,
            printers_responsibles=printers_responsibles
        )