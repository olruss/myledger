from dataclasses import dataclass
from decimal import Decimal
from enum import Enum, StrEnum
from datetime import date, datetime
from uuid import UUID


class Account(StrEnum):
    SO = "Scotia Oleg - 1013"
    SJ = "Scotia Jane - 4010"
    TD = "TD Oleg"
    SD = "Scotia Debit - 8589"
    CASH = "Cash"
    CIBC = "CIBC Oleg"


class NWP(StrEnum):
    NEEDS = "N"
    WANTS = "W"
    PLANNED = "P"
    REGULAR = "R"
    TRANSACTION = "X"


@dataclass(kw_only=True, frozen=True)
class InputMetadata:
    dt: datetime
    raw_input: str
    user_id: str
    user_name: str
    group_id: str


Category = Enum("Category", [
    "grocery",
    "home",
    "kids",
    "kids_toys",
    "health",
    "auto",
    "transportation",
    "fun",
    "clothes",
    "gifts",
    "other",
    "bills",
    "bills_utilities",
    "bills_internet",
    "bills_mobile",
    "auto_gas",
    "alchogol",
    "xfer",
    ## Income categories
    "salary",
    "rental inc",
    "income",
    "benefits",
])


@dataclass(kw_only=True, frozen=True)
class Expense:
    account: Account
    date: date
    amount: float
    recipient: str
    nwp: NWP
    category: str
    comment: str
    tag: str
    raw_input: str | None = None

    def __str__(self):
        return f"{self.nwp} {self.amount} {self.account} {self.recipient} [{self.category}] {self.comment} {self.tag}"
    

@dataclass(kw_only=True, frozen=True)
class GoogleRecord(Expense):
    transaction_id: int | None
    input_type: str
    current_date: str
    user_name: str | None = None


@dataclass(kw_only=True, frozen=True)
class ExportRowDTO:
    account: Account
    date: datetime.date
    recipient: str
    amount: Decimal
    category: str
    comment: str
    _raw: str


@dataclass(kw_only=True, frozen=False)
class InputTokens:
    amount: float
    recipient: str
    category: str | None = None
    nwp: NWP | None = None
    account: Account | None = None
    comment: str | None = None
    date: str | None = None
    raw: str = ""

    def __str__(self):
        return (
            f"nwp: {self.nwp}, "
            f"amount: {self.amount}, "
            f"account: {self.account}, "
            f"category: {self.category}, "
            f"recipient: {self.recipient}, "
            f"comment: {self.comment}, "
            f"date: {self.date}"
        )