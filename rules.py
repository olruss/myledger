from models import InputTokens


CATEGORY_MARKS = {
    "xfer": "X",
    "benefits": "I",
    "salary": "I",
    "rent_inc": "I",
    "passive": "I",
}

class R:
    category: str
    recipient: str | None = None


class Rule:
    def __init__(self, category, recipient_contains=None, comment_contains=None, recipient=None):
        self.category = category
        self.recipient_contains = recipient_contains or []
        
    def matches_recipient(self, recipient):
        recipient = recipient.lower().strip()
        return any(patt in recipient for patt in self.recipient_contains)
    
    def matches_comment(self, recipient):
        recipient = recipient.lower().strip()
        return any(patt in recipient for patt in self.comment_contains)
    
    def apply(self, tok: InputTokens):
        if self.matches_recipient(tok.recipient):
            return self.category
        if self.matches_comment(tok.comment or ""):
            return self.category
        return None
 
CATEGORY_RULES = (
    Rule("auto:gas", ["costco gas"]),
    Rule("gro", ["costco", "walmart", "larama"]),
    Rule("xfer", ["payment thank you"], comment_contains=["interactive bro"]),
    Rule("benefits", ["provincial payment"]),
    Rule("auto:parking", ["town of goderich"]),
    Rule("ibill", ["annual fee"])
)


def recipient_contains(*patterns):
    def apply(tokens: InputTokens):
        recipient = tokens.recipient.lower().strip()
        if any(patt in recipient for patt in patterns):
            return tokens.category
        return None
    return apply

def comment_contains(*patterns):
    def apply(tokens: InputTokens):
        comment = tokens.comment.lower().strip() if tokens.comment else ""
        if any(patt in comment for patt in patterns):
            return tokens.category
        return None
    return apply


def apply_category_rules(tokens: InputTokens):
    for rule in CATEGORY_RULES:
        category = rule.apply(tokens)
        if category:
            return category
    return None


def get_mark(category: str):
    return CATEGORY_MARKS.get(category, "")