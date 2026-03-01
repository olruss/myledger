
from dicts import ALIAS_TO_RECIPIENT, CATEGORIES, RECIPIENTS, RECIPIENTS_PRIMARY_RULES
from models import NWP, Category, Expense, InputTokens
from rules import apply_category_rules, get_mark


def _map_recipient(recipient):
    recipient = recipient.lower().strip()

    for rname, patt in RECIPIENTS_PRIMARY_RULES.items():
        if patt in recipient:
            return rname

    if recipient in ALIAS_TO_RECIPIENT:
        return ALIAS_TO_RECIPIENT[recipient]
    for rname, rdata in RECIPIENTS.items():
        for patt in rdata.get("aliases", []):
            if patt in recipient:
                return rname
    for rname, rdata in RECIPIENTS.items():
        for patt in rdata.get("contains", []):
            if patt in recipient + comment:
                return rname

    return recipient


def _category_from_recipient(text: str):
    if not text:
        return None, None
    recipient = _map_recipient(text)
    if recipient is None:
        return None, None
    recipient_category, recipient_nwp = RECIPIENTS.get(recipient, {}).get('cat'), \
                                        RECIPIENTS.get(recipient, {}).get('nwt')
    
    return recipient_category, recipient_nwp

CATEGORY_ALIASES = {}

def _parse_category(text: str, like=True):
    if not text:
        return None
    text = text.lower().strip()
    if not CATEGORY_ALIASES:
        for category, data in CATEGORIES.items():
            for alias in data.get('patterns', []):
                CATEGORY_ALIASES[alias.lower()] = category
                CATEGORY_ALIASES[category.name] = category
    
    if text in CATEGORY_ALIASES:
        return CATEGORY_ALIASES[text]
    
    if like:
        for alias, category in CATEGORY_ALIASES.items():
            if alias in text:
                return category
    
    return None

def _category_from_amount(amount: float):
    # Fallback rules based on amount
    if 50 <= amount <= 200:
        return Category.other, NWP.NEEDS
    elif amount > 500:
        return Category.other, NWP.PLANNED
    else:
        return Category.other, NWP.WANTS
    
def parse_category(tokens: InputTokens) -> tuple[str, NWP]:
    """
    Define category and NWP based on comment, recipient, and amount.
    Returns a tuple of (category, NWP)
    """
    # Define based on recipient first
    category, nwp = None, None

    recipient_category, recipient_nwp = _category_from_recipient(tokens.recipient)
    # category_category = _parse_category(tokens.category)
    # comment_category = _parse_category(tokens.comment)
    # todo: use category from tokens.category if it exists
    category_category, comment_category = None, None
    
    raw_category = None
    # if not recipient_category and comment_category:
    #     raw_category = _parse_category(tokens.raw)
    
    category = category_category or recipient_category or comment_category or raw_category
    if not category:
        category, nwp = _category_from_amount(tokens.amount)
    nwp = recipient_nwp or nwp or CATEGORIES.get(category, {}).get('nwp', NWP.NEEDS)

    return category, nwp


def parse_expense(tokens: InputTokens) -> Expense:
    # recipient = _map_recipient(tokens.recipient) or _map_recipient(tokens.comment or "")
    date = tokens.date or date.today()  # todo: it's not a parser to decide
    category = apply_category_rules(tokens)
    mark = get_mark(category)

    return Expense(
        account=tokens.account,
        date=date,
        amount=tokens.amount,
        recipient=tokens.recipient,
        nwp=mark,
        category=category,
        comment=tokens.comment or "",
        tag=date.strftime('%Y-%m'),
        raw_input=tokens.raw
    )
