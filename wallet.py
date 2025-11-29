from sqlalchemy import Column, String, Float
from database import Base

class Wallet(Base):
    __tablename__ = "wallets"

    wallet_number = Column(String(10), primary_key=True)
    wallet_type = Column(String, nullable=False)
    balance = Column(Float, default=0.0)

    def __init__(self, wallet_number, wallet_type, balance=0.0):
        self.wallet_number = wallet_number
        self.wallet_type = wallet_type.lower()

        if self.wallet_type == "student":
            self.balance = 1000.0
        else:
            self.balance = balance

