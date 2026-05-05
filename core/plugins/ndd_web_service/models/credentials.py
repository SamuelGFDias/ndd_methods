from dataclasses import dataclass

@dataclass
class Credentials:
    dealer: str
    email: str
    password: str
    user_account_id: int | None = None
    supplier_id: int | None = None