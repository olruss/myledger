from decimal import Decimal
import logging
import os
import csv
import datetime as dt

from categorizer.categorizer import Categorizer
from categorizer.rules import RULES
from goo import get_sheets_client
from models import Account, Expense, GoogleRecord, InputTokens
from collections import namedtuple

from expense_parser import parse_expense

logging.basicConfig(level=logging.INFO)


# todo: need to be simplified
# reduce list of recipients
# define category only based on recipient

ROWS_SEEN = set()
categorizer = Categorizer(RULES)

def _hash_row(row):
    return hash(tuple(row))

def iter_csv_rows(file_path):
    rows_seen = set()

    with open(file_path, newline='') as csvfile:
        sample = csvfile.read(2048)
        csvfile.seek(0)
        has_header = csv.Sniffer().has_header(sample)
        reader = csv.reader(csvfile)
        if has_header:
            next(reader, None)  # Skip header row
        for row in reader:
            if _hash_row(row) in ROWS_SEEN:
                logging.info(f"Duplicate: {row} -- {file_path.split('/')[-1]}")
                continue
            rows_seen.add(_hash_row(row))
            yield row, None
        
    ROWS_SEEN.update(rows_seen)


def categorize_expense(description, sub_description, amount, transaction_type):
    desc = description.lower().strip()
    sub_desc = (sub_description or "").lower().strip()
    amount = float(amount) if amount else 0
    
    # Income (I): Paychecks and benefits
    if transaction_type.lower() == "credit":
        income_keywords = ["payroll", "deposit", "benefit", "scotiabank transit"]
        if any(kw in desc or kw in sub_desc for kw in income_keywords):
            return "I", "income"
        return None, None  # Skip other credits
    
    # Transfers (X): All transfers and inter-account movements
    transfer_keywords = [
        "transfer", "payment", "pre-authorized", "thank you", "loc pay", "autopay",
        "interac e-transfer", "crd. card bill payment", "cibc", "mastercard"
    ]
    if any(kw in desc or kw in sub_desc for kw in transfer_keywords):
        return "X", description
    
    # Special rule for Ikea
    if "ikea" in desc or "ikea" in sub_desc:
        return ("N" if amount > 50 else "W"), "house" if amount > 50 else "hobbies"
    
    # Regular (R): bills and similar recurring payments
    regular_keywords = [
        "bill", "bills", "hydro", "enbridge", "waterloo north hydro", "cityofwaterloo", "city of burlington",
        "virgin plus", "freedom mobile", "fongo", "internet", "rogers", "bell", "teksavvy", "utility", "utilities", "rent", "rental", "lease"
    ]
    for kw in regular_keywords:
        if kw in desc or kw in sub_desc:
            return "R", "bills"

    # Needs (N): Essential expenses
    needs_rules = {
        "home": ["enbridge", "waterloo north hydro", "hydro", "rent", "rental", "lease"],
        "groceries": ["costco wholesale", "t&t supermarket", "walmart", "wmt suprctr", "freshco", "vincenzo's", "goodness me", "metro", "superstore", "loblaws", "no frills"],
        "auto": ["lube", "enterprise rent-a-car", "mto", "kia", "mr lube", "car wash", "auto"],
        "auto:gas": ["costco gas", "canadian tire gas", "esso", "petro-canada", "shell", "ultramar", "pioneer"],
        "kids": ["once upon a child", "toys r us", "mastermind toys", "child care", "daycare"],
        "health": ["grand river hospital", "pharmacy", "dentist", "optometrist", "clinic"]
    }
    for subcat, keywords in needs_rules.items():
        if any(kw in desc or kw in sub_desc for kw in keywords):
            return "N", subcat

    # Wants (W): Non-essentials
    wants_rules = {
        "alchogol": ["lcbo", "beer store", "wine rack"],
        "gifts": ["gift", "present", "birthday", "wedding", "anniversary"]
    }
    for subcat, keywords in wants_rules.items():
        if any(kw in desc or kw in sub_desc for kw in keywords):
            return "W", subcat
    
    # Default: Wants for small amounts, Needs for large
    return "W", "misc" if amount < 50 else "bills"

def map_recipient(description):
    desc = description.lower().strip()
    mappings = {
        "costco": "Costco",
        "enbridge": "Enbridge",
        "waterloo north hydro": "Waterloo Hydro",
        "cityofwaterloo": "City of Waterloo",
        "city of burlington": "Burlington",
        "cibc": "CIBC",
        "mastercard": "CIBC",
        "interac e-transfer": "Interac",
        "shoppers drug mart": "Shoppers",
        "walmart": "Walmart",
        "wmt suprctr": "Walmart",
        "canadian tire": "Canadian Tire",
        "t&t supermarket": "T&T",
        "mcdonald's": "McDonald's",
        "google one": "Google",
        "temu": "Temu",
        "virgin plus": "Virgin",
        "decathlon": "Decathlon",
        "best buy": "Best Buy",
        "chatgpt plus": "OpenAI",
        "sports": "Sports",
        "uber": "Uber",
        "goodness me": "Goodness Me",
        "mto": "MTO",
        "enterprise rent-a-car": "Enterprise",
        "fongo": "Fongo",
        "freedom mobile": "Freedom",
        "zoup!": "Zoup",
        "grand river hospital": "Hospital",
        "vincenzo's": "Vincenzo's",
        "once upon a child": "Once Upon a Child",
        "ups": "UPS",
        "the ups store": "UPS Store",
        "tasty deli": "Tasty Deli",
        "sport chek": "Sport Chek",
        "cdn intl auto show": "Auto Show",
        "freshco": "FreshCo",
        "metro toronto": "Metro Toronto",
        "pre-authorized payment": "CIBC",
        "parking": "Parking",
        "Mb-Credit Card": "Credit Card Autopay",
        "ikea": "Ikea",
        "staples": "Staples",
    }
    for key, value in mappings.items():
        if key.lower() in desc:
            return value
    return None

CIBCRow = namedtuple("CIBCRow", ["Date", "Recipient", "Debit", "Credit", "Account"])
ScotiaDebitRow = namedtuple("ScotiaRow", ["date", "description", "sub_description", "type_of_transaction", "amount", "balance"])
ScotiaCreditRow = namedtuple("ScotiaRow", ["date", "description", "sub_description", "status", "type_of_transaction", "amount"])
TDRow = namedtuple("TDRow", ["date", "description", "withdrawal", "deposit", "balance"])


def cibc_processor(account):
    """Create a processor function for CIBC rows."""
    def _processor(row):
        logging.debug(f"Processing CIBC row: {row}")
        row_tuple = CIBCRow(
            Date=dt.date.fromisoformat(row[0]),
            Recipient=row[1],
            Debit=Decimal(row[2]) if row[2] else Decimal(0),
            Credit=Decimal(row[3]) if row[3] else Decimal(0),
            Account=row[4] if len(row) > 4 else None    
        )
        return InputTokens(
            account=account,
            date=row_tuple.Date,
            recipient=row_tuple.Recipient,
            amount= row_tuple.Debit - row_tuple.Credit,
            comment=row_tuple.Recipient + " " + (row_tuple.Account or ""),
            raw=",".join(row)
        )
    return _processor


def td_processor(account):
    """Create a processor function for CIBC rows."""
    def _processor(row):
        logging.debug(f"Processing TD row: {row}")
        row_tuple = TDRow(
            date=dt.date.fromisoformat(row[0]),
            description=row[1],
            withdrawal=Decimal(row[2]) if row[2] else Decimal(0),
            deposit=Decimal(row[3]) if row[3] else Decimal(0),
            balance=Decimal(row[4]) if row[3] else Decimal(0)
        )
        return InputTokens(
            account=account,
            date=row_tuple.date,
            recipient=row_tuple.description,
            amount=row_tuple.withdrawal - row_tuple.deposit,
            comment=row_tuple.description + " " + str(row_tuple.balance),
            raw=",".join(row)
        )
    return _processor


def scotia_debit_processor(account):
    def _processor(row):
        logging.debug(f"Processing Scotia row: {row}")
        row_tuple = ScotiaDebitRow(
            date=dt.date.fromisoformat(row[1]),
            description=row[2],
            sub_description=row[3],
            type_of_transaction=row[4],
            amount=-Decimal(row[5]),
            balance=Decimal(row[6])
        )
        return InputTokens(
            account=account,
            date=row_tuple.date,
            recipient=row_tuple.description,
            comment=row_tuple.sub_description,
            amount=row_tuple.amount,
            raw=",".join(row)
        )
    return _processor


def scotia_credit_processor(account):
    def _processor(row):
        logging.debug(f"Processing Scotia row: {row}")
        row_tuple = ScotiaCreditRow(
            date=dt.date.fromisoformat(row[1]),
            description=row[2],
            sub_description=row[3],
            status=row[4],
            type_of_transaction=row[5],
            amount=Decimal(row[6])
        )
        return InputTokens(
            account=account,
            date=row_tuple.date,
            recipient=row_tuple.description,
            comment=row_tuple.sub_description,
            amount=row_tuple.amount,
            raw=",".join(row)
        )
    return _processor

def get_processor(filename) -> Account:
    """Determine the account type and flags based on the filename."""
    if "1013" in filename.lower():
        return scotia_credit_processor(Account.SO)
    elif "4010" in filename.lower():
        return scotia_credit_processor(Account.SJ)
    elif "cibc" in filename.lower():
        return cibc_processor(Account.CIBC)
    elif "8589" in filename.lower():
        return scotia_debit_processor(Account.SD)
    elif any(p in filename.lower() for p in ("td", "accountactivity")):
        return td_processor(Account.TD)
    else:
        raise Exception(f"Unknown account export: {filename}")


def write_output_file(output_file, all_data):
    """Write processed data to the output file."""
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([
            "TAG", "ACCOUNT", "DATE", "RECIPIENT", "Category", "Comment", "AMOUNT", "NWP", "InputType", "User", "timestamp", "RawInput"
        ])
        writer.writerows(all_data)
    print(f"Processed data saved to {output_file}")

def get_files(input_folder):
    """Get all CSV files from the input folder."""
    for root, _, files in os.walk(input_folder):
        for file in files:
            if file.lower().endswith('.csv'):
                yield os.path.join(root, file)
            else:
                logging.debug(f"Skipping non-CSV file: {file}")

def convert_exports():
    input_folder = "/mnt/c/Users/funny/Downloads/bank_exports"
    
    
    for file in get_files(input_folder):
        processor = get_processor(file)
        for row, _ in iter_csv_rows(file):
            toks = processor(row)
            yield toks


def save_expenses(expenses: list[Expense]):
    client = get_sheets_client()
    # Save to Google Sheets
    last_id = client.get_transaction_id()
    def _id():
        nonlocal last_id
        last_id += 1
        return last_id
    
    records = [
        GoogleRecord(
            user_name="Oleg",
            current_date=dt.date.today.isoformat(),
            input_type="export",
            transaction_id=_id(),
            **expense.__dict__,
        )
        for expense in expenses
    ]
    
    client.append_record(records)


def write_output_file(expenses):
    """Write processed data to the output file."""
    version = 1
    output_file = f"/mnt/c/Users/funny/Downloads/bank_out/combined_expenses_{dt.date.today().isoformat()}_{version}.csv"
    
    while os.path.exists(output_file):
        version += 1
        output_file = f"/mnt/c/Users/funny/Downloads/bank_out/combined_expenses_{dt.date.today().isoformat()}_{version}.csv"

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    def _row(record):
        return [
            "", # transaction_id, will be generated by Google Sheets
            record.tag,
            record.account.value,
            record.date.isoformat(),
            record.recipient,
            str(record.amount),
            "",
            record.category if record.category else '',
            record.nwp if record.nwp else '',
            record.comment or '',
            "export",
            "Oleg",
            dt.date.today().isoformat(),
            record.raw_input
        ]
    
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        for expense in expenses:
            writer.writerow(_row(expense))

    print(f"Processed data saved to {output_file}")


def process_expenses(filter=None):
    for tok in convert_exports():
        if filter and not filter(tok):
            continue
        yield categorizer.categorize(tok)


def build_filter(date_from=None, date_to=None, accounts: list[Account] | None = None):
    def _filter(tok: InputTokens):
        if date_from and tok.date < date_from:
            logging.debug(f"Filtering out {tok} before {date_from}")
            return False
        if date_to and tok.date > date_to:
            logging.debug(f"Filtering out {tok} after {date_to}")
            return False
        if accounts and tok.account not in accounts:
            logging.debug(f"Filtering out {tok} not in accounts {accounts}")
            return False
        return True
    return _filter

def main():
    filter = build_filter(
        date_from=dt.date(2026, 1, 17),
        # date_to=dt.date(2025, 10, 31),
        # accounts=[Account.SD]
    )
    write_output_file(process_expenses(filter))


# Usage
if __name__ == "__main__":
    main()