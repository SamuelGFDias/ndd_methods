# NDD Print WebService Client

Solução modular e testável para consumir os endpoints SOAP da NDD Print API com arquitetura OOP/SOLID.

## 📦 Estrutura do Projeto

```
ndd_methods/
├── enums/                  # Enumerações e constantes
│   ├── service_names.py   # Nomes de serviços, hosts, endpoints
│   ├── operations.py      # Operações/métodos disponíveis
│   └── field_types.py     # Tipos de campos de dados
├── models/                 # Modelos de dados Pydantic
│   ├── request.py         # Modelos de requisição
│   ├── response.py        # Modelos de resposta
│   └── soap.py            # Estruturas SOAP
├── services/              # Serviços SOAP (implementação)
│   ├── base.py            # Classe abstrata BaseService
│   ├── general_data.py    # GeneralData2Service
│   ├── ondemand_data.py   # OnDemandDataService
│   ├── events_data.py     # EventsDataService
│   └── supplier_orders.py # SupplierOrdersService
├── repositories/          # Injeção de dependência
│   └── service_factory.py # ServiceFactory e ServiceContainer
├── utils/                 # Utilitários
│   └── soap_builder.py    # Builder SOAP, parser, headers
├── tests/                 # Testes
├── config.py              # Configurações
├── app.py                 # Aplicação exemplo
└── requirements.txt       # Dependências Python
```

## 🎯 Princípios SOLID Implementados

### Single Responsibility
- **BaseService**: Responsável apenas por SOAP requests/responses
- **SoapBuilder/SoapParser**: Responsáveis por construir/parsear XML
- **ServiceFactory**: Responsável apenas por criar instâncias
- **Models**: Responsáveis apenas por validação de dados

### Open/Closed
- **BaseService**: Aberto para extensão (novos serviços herdam dela)
- **Enums**: Abertos para adicionar novos valores sem modificar código

### Liskov Substitution
- Todos os serviços herdam de **BaseService** e implementam a mesma interface
- Podem ser substituídos um pelo outro

### Interface Segregation
- **BaseService**: Define apenas métodos abstratos necessários
- Serviços específicos implementam apenas suas operações

### Dependency Inversion
- **ServiceContainer**: Permite injeção de dependência
- Código não depende de implementações, depende de abstrações

## 🚀 Como Usar

### 1. Setup Inicial

```bash
# Copiar arquivo de configuração
cp .env.example .env

# Editar .env com suas credenciais
nano .env

# Instalar dependências
pip install -r requirements.txt
```

### 2. Usando ServiceContainer (Recomendado)

```python
from repositories import ServiceContainer
from models import GetEnterprisesRequest

# Criar container com DI
container = ServiceContainer(timeout=30, max_retries=3)

# Criar request
request = GetEnterprisesRequest(
    dealer_name="Inove",
    dealer_user_email="user@example.com",
    dealer_user_password="password",
    fields_list="EnterpriseID;EnterpriseName;EnterpriseKey"
)

# Chamar serviço
response = await container.general_data.get_enterprises(request)

if response.success:
    for enterprise in response.data:
        print(f"Enterprise: {enterprise['EnterpriseName']}")
```

### 3. Usando ServiceFactory Diretamente

```python
from repositories import ServiceFactory
from models import GetPrintersRequest

# Obter serviço
service = ServiceFactory.get_general_data_service()

# Usar serviço
response = await service.get_printers(request)
```

### 4. Usando Enums para Configuração

```python
from enums import ServiceName, ServiceHostMapping, Operation

# Obter host para um serviço
host = ServiceHostMapping.get_host_for_service(ServiceName.GENERAL_DATA2)
# Resultado: "api-counters.nddprint.com"

# Obter endpoint
endpoint = ServiceHostMapping.get_endpoint_for_service(ServiceName.EVENTS_DATA)
# Resultado: "https://api-events.nddprint.com/EventsWS/EventsData.asmx"
```

## 📝 Serviços Disponíveis

### GeneralData2Service
```python
# Printers
await service.get_printers(request)

# Enterprises
await service.get_enterprises(request)

# Sites
await service.get_sites(request)

# Supply models
await service.get_supply_models(request)

# Stocks
await service.get_dealer_stocks(request)
await service.set_stocks_responsible(request)
await service.remove_stocks_responsible(request)

# And more...
```

### EventsDataService
```python
await service.get_printers_events(request)
await service.get_system_events(request)
```

### OnDemandDataService
```python
await service.get_suprimentos(request)
```

### SupplierOrdersService
```python
await service.get_active_shipments_for_supplier(request)
```

## 🧪 Testando

```bash
# Rodar todos os testes
pytest tests/

# Rodar testes com verbosidade
pytest tests/ -v

# Rodar testes específicos
pytest tests/test_general_data.py -v
```

## 📚 Modelos de Dados

Todos os modelos usam **Pydantic v2** para validação robusta:

```python
from models import GetPrintersRequest, PrintersResponse

# Request - validação automática
request = GetPrintersRequest(
    dealer_name="Inove",
    dealer_user_email="user@example.com",
    dealer_user_password="password",
    enterprise_id=37341
)

# Response - tipagem e validação
response: PrintersResponse = await service.get_printers(request)
if response.success:
    for printer in response.data:
        print(printer.printer_name)
```

## 🔧 Configuração

Arquivo `config.py` usando `pydantic-settings`:

```python
from config import settings

# Carregar do .env automaticamente
print(settings.DEALER_NAME)
print(settings.TIMEOUT_SECONDS)
```

## 📋 Enums Disponíveis

### ServiceName
```python
from enums import ServiceName

ServiceName.GENERAL_DATA2
ServiceName.ONDEMAND_DATA
ServiceName.EVENTS_DATA
ServiceName.SUPPLIER_ORDERS
```

### Operation
```python
from enums import Operation

Operation.GET_ENTERPRISES
Operation.GET_PRINTERS
Operation.GET_SUPPLY_MODELS
# ... e mais 15+
```

### FieldType
```python
from enums import FieldType

FieldType.ENTERPRISE_ID
FieldType.PRINTER_NAME
FieldType.SUPPLY_MODEL_ID
# ... e mais
```

## 🛠️ Utilitários SOAP

### SoapBuilder
```python
from utils import SoapBuilder

xml = SoapBuilder.build_envelope(
    operation="GetEnterprises",
    namespace="nddprint.com/api/",
    properties={"dealerName": "Inove"}
)

soap_action = SoapBuilder.build_soap_action("GetEnterprises")
```

### SoapParser
```python
from utils import SoapParser

parsed = SoapParser.parse_response(xml_response)
# {"success": True, "data": [...]}
```

### SoapHeaders
```python
from utils import SoapHeaders

headers = SoapHeaders.build_headers(
    operation="GetEnterprises",
    host="api-general.nddprint.com"
)
```

## 🔐 Boas Práticas

✅ **Fazer:**
- Usar `ServiceContainer` para DI
- Validar requests com Pydantic models
- Usar `async/await` para I/O não-bloqueante
- Tratar exceções apropriadamente
- Usar enums para valores fixos

❌ **Não fazer:**
- Hardcoding credentials (usar .env)
- Strings mágicas (usar enums)
- Ignorar validações (sempre usar models)
- Múltiplas instâncias de serviço (usar factory)

## 📖 Exemplo Completo

```python
import asyncio
from repositories import ServiceContainer
from models import GetEnterprisesRequest

async def main():
    # Setup
    container = ServiceContainer()
    
    # Request
    request = GetEnterprisesRequest(
        dealer_name="Inove",
        dealer_user_email="user@example.com",
        dealer_user_password="password"
    )
    
    # Call service
    response = await container.general_data.get_enterprises(request)
    
    # Handle response
    if response.success:
        print(f"Found {len(response.data)} enterprises")
        for enterprise in response.data:
            print(f"- {enterprise['EnterpriseName']}")
    else:
        print(f"Error: {response.error}")

asyncio.run(main())
```

## 🤝 Contribuindo

1. Seguir princípios SOLID
2. Adicionar tipos (type hints)
3. Documentar novos métodos
4. Adicionar testes unitários
5. Validar com linters

## 📄 Licença

Projeto privado para NDD Print
