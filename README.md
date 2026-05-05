# NDD Print WebService - Testes de Integração

Cliente Python assíncrono para testar integração com os endpoints SOAP da NDD Print API.

## 📦 Estrutura do Projeto

```
ndd_methods/
├── core/plugins/ndd_web_service/
│   ├── constants/              # Service names, operations, templates
│   ├── models/                 # Modelos Pydantic (Enterprise, Printer, etc)
│   ├── network/                # Cliente SOAP
│   ├── services/               # Serviços SOAP
│   ├── utils/                  # XML parser
│   └── ndd_methods.py          # NddWebService principal
├── utils/                      # Utilitários globais
├── config.py                   # Configuração via .env
├── app.py                      # Script de teste
└── requirements.txt            # Dependências
```

## 🚀 Quick Start

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar credenciais
Criar `.env`:
```env
DEALER_NAME=seu_dealer
DEALER_USER_EMAIL=seu_email@example.com
DEALER_USER_PASSWORD=sua_senha
USER_ACCOUNT_ID=12345
SUPPLIER_ID=67890
TIMEOUT_SECONDS=30
```

### 3. Executar testes
```bash
python app.py
```

## 📝 Exemplo de Uso

```python
import asyncio
from dotenv import load_dotenv
import httpx

from core.plugins.ndd_web_service.models import Credentials
from core.plugins.ndd_web_service.services import SOAPRequest, NddWebService
from config import Settings

load_dotenv()

async def main():
    config = Settings()
    async with httpx.AsyncClient(timeout=config.TIMEOUT_SECONDS) as client:
        credentials = Credentials(
            config.DEALER_NAME,
            config.DEALER_USER_EMAIL,
            config.DEALER_USER_PASSWORD,
            user_account_id=config.USER_ACCOUNT_ID,
            supplier_id=config.SUPPLIER_ID
        )
        
        service = NddWebService(SOAPRequest(client, credentials))
        
        # Buscar empresas
        enterprises = await service.fetch_enterprises()
        for enterprise in enterprises:
            print(f"Enterprise: {enterprise.enterprise_name}")
        
        # Buscar impressoras
        if enterprises:
            printers = await service.fetch_printers(enterprises[0].enterprise_id)
            for printer in printers:
                print(f"Printer: {printer.printer_name}")

asyncio.run(main())
```

## 📚 Operações Disponíveis

```python
# Dados básicos
await service.fetch_enterprises()
await service.fetch_printers(enterprise_id)
await service.fetch_sites(enterprise_id)

# Estoques
await service.fetch_stocks()
await service.fetch_items_stock(stock_id)
await service.fetch_stock_groups()
await service.fetch_stocks_responsibles(stock_id)
await service.set_stock_responsible(stock_id, user_id, permission_id)
await service.remove_stock_responsible(stock_id, user_id)

# Contadores
await service.fetch_counters(date, serial_number)
await service.fetch_printers_slots(enterprise_id, printer_id)

# Demandas de suprimentos
await service.fetch_supply_demands()
await service.fetch_replenishments()
await service.generate_supplier_order(demands_list)
await service.fetch_integration_supply_demands()

# Envios
await service.fetch_active_shipments()
await service.fetch_shipment_items(shipment_id)

# Contas
await service.fetch_user_accounts()
```

## 🧪 Modelos

Todos os modelos usam Pydantic v2 com validação automática:

- **Enterprise**: Empresa (ID, nome, chave)
- **Printer**: Impressora (nome, marca, modelo, série, localização)
- **Site**: Localidade (ID, nome, país, estado, cidade)
- **SupplyDemand**: Demanda de suprimento (ID, tipo, status, data esperada)
- **Shipment**: Envio (ID, status, data esperada)
- **ItemShipment**: Item de envio (modelo, marca, quantidade, serial)

## 🔧 Configuração

Variáveis de ambiente (`.env`):
- `DEALER_NAME`: Nome do dealer
- `DEALER_USER_EMAIL`: Email do dealer
- `DEALER_USER_PASSWORD`: Senha
- `USER_ACCOUNT_ID`: ID da conta de usuário
- `SUPPLIER_ID`: ID do fornecedor
- `TIMEOUT_SECONDS`: Timeout HTTP (padrão: 30)

## 📊 Dependências

- **httpx**: Cliente HTTP assíncrono
- **pydantic**: Validação de dados
- **pydantic-settings**: Config management
- **python-dotenv**: Carregamento de .env
- **pytest**: Testes
- **pytest-asyncio**: Suporte async em testes

## 🚧 Estado

✅ Cliente SOAP funcional
✅ 15+ operações testadas
✅ Modelos Pydantic
✅ Configuração via .env

## 📄 Licença

Projeto privado para NDD Print
