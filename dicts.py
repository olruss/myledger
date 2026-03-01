from models import NWP, Category


CATEGORIES = {
    # Grocery and Food (NEEDS)
    Category.grocery: {
        'nwp': NWP.NEEDS,
        'patterns': [
            # aliases for grocery items
            'grocery', 'supermarket', 'food', 'groceries', 'market',
            'store', 'shop', 'produce', 'meat', 'dairy',
            # Basic groceries
            'bread', 'milk', 'eggs', 'cheese', 'yogurt', 'butter', 'margarine',
            'flour', 'sugar', 'salt', 'pepper', 'oil', 'vinegar', 'rice', 'pasta',
            'cereal', 'oatmeal', 'juice', 'water', 'coffee', 'tea',
            # Produce
            'fruit', 'apple', 'banana', 'orange', 'lemon', 'lime', 'berries',
            'vegetables', 'carrot', 'potato', 'onion', 'garlic', 'tomato',
            'lettuce', 'cucumber', 'pepper', 'broccoli', 'cauliflower',
            # Meat and proteins
            'meat', 'chicken', 'beef', 'pork', 'fish', 'salmon', 'tuna',
            'shrimp', 'tofu', 'beans', 'lentils', 'nuts',
            # Pantry items
            'canned', 'frozen', 'spices', 'herbs', 'sauce', 'condiments',
            'snacks', 'chips', 'crackers', 'cookies'
        ]
    },

    # Home and Household (NEEDS + PLANNED)
    Category.home: {
        'nwp': NWP.NEEDS,
        'patterns': [
            # aliases for home items
            'home', 'household', 'residence', 'apartment', 'condo',
            'furniture', 'appliance', 'kitchen', 'bathroom', 'cleaning',
            'laundry', 'storage', 'organization', 'decoration',
            # Cleaning supplies
            'cleaner', 'soap', 'detergent', 'sponge', 'brush', 'mop', 'broom',
            'vacuum', 'bleach', 'disinfectant', 'wipes', 'paper towel',
            'trash bags', 'garbage bags',
            # Bathroom essentials
            'toilet paper', 'tissue', 'toothpaste', 'toothbrush', 'floss',
            'shampoo', 'conditioner', 'deodorant', 'razor', 'shaving',
            # Household items
            'light bulb', 'battery', 'tape', 'glue', 'scissors', 'tools',
            'hammer', 'screwdriver', 'nail', 'screw',
            # Home improvement/furniture/appliances (PLANNED)
            'furniture', 'sofa', 'couch', 'chair', 'table', 'desk', 'bed',
            'mattress', 'dresser', 'shelf', 'cabinet', 'appliance', 'fridge',
            'refrigerator', 'stove', 'oven', 'microwave', 'dishwasher',
            'washer', 'dryer', 'air conditioner', 'heater', 'renovation',
            'repair', 'paint', 'carpet', 'flooring', 'window', 'door'
        ]
    },

    # Kids (NEEDS + WANTS)
    Category.kids: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'kids', 'children', 'child', 'baby', 'toddler',
            'baby', 'child', 'toddler',
            'diaper', 'wipes', 'formula', 'baby food', 'pacifier',
            'stroller', 'car seat', 'crib', 'high chair',
            'school', 'tuition', 'textbook', 'notebook', 'pencil', 'pen',
            'backpack', 'lunch box', 'uniform', 'calculator', 'computer',
            'laptop', 'tablet', 'education', 'course', 'class', 'tutoring',
            'daycare', 'childcare', 'babysitting'
        ]
    },
    Category.kids_toys: {
        'nwp': NWP.WANTS,
        'patterns': [
            'kids:toys', 'kids_toys', 'children:toys', 'child:toys', 'baby:toys',
            'toy', 'game', 'puzzle', 'book', 'lego', 'hotwheels', "cars", 'doll',
            'ball', 'bat', 'action figure', 'stuffed animal', 'video game', 'console',
            'playset', 'blocks',
            'bike', 'scooter', 'skateboard', 'helmet',
            'swimming', 'soccer', 'basketball', 'baseball', 'art supplies',
            'craft', 'paint', 'playdough', 'camp', 'party'
        ]
    },

    # Health and Medical (NEEDS)
    Category.health: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'health', 'medical', 'wellness', 'doctor', 'dentist', 'physician',
            'doctor', 'dentist', 'physician', 'clinic', 'hospital', 'emergency',
            'prescription', 'medicine', 'medication', 'pharmacy', 'vitamin',
            'supplement', 'bandage', 'first aid', 'insurance', 'copay',
            'dental', 'eye', 'vision', 'glasses', 'contacts', 'therapy',
            'vaccination', 'shot', 'flu shot', 'medical test'
        ]
    },

    # Auto (NEEDS)
    Category.auto: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'auto', 'automobile', 'vehicle', 'transportation',
            'oil change', 'tire', 'tires', 'brake',
            'battery', 'windshield', 'wiper', 'filter', 'spark plug',
            'maintenance', 'repair', 'service', 'inspection',
            'registration', 'license', 'parking',
            'bus', 'train', 'taxi', 'uber', 'lyft'
        ]
    },
    Category.auto_gas: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'auto:gas', 'auto_gas', 'gasoline', 'petrol', 'gas', 'fuel',
            'gas', 'fuel', 'petrol', 'diesel'
        ]
    },

    # Fun/Entertainment (WANTS)
    Category.fun: {
        'nwp': NWP.WANTS,
        'patterns': [
            'fun', 'entertainment', 'leisure', 'hobby', 'activity',
            'bar', 'pub', 'restaurant', 'cafe', 'coffee',
            'movie', 'theatre', 'concert', 'show', 'ticket', 'game', 'gaming',
            'playstation', 'xbox', 'nintendo', 'stream', 'netflix', 'spotify',
            'music', 'book', 'magazine', 'hobby', 'craft', 'sport', 'gym',
            'fitness', 'golf', 'tennis', 'ski', 'snowboard'
        ]
    },

    # Clothes (NEEDS + WANTS)
    Category.clothes: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'clothes', 'apparel', 'fashion', 'clothing', 'wear',
            'shirt', 't-shirt', 'pants', 'jeans', 'socks', 'underwear',
            'shoes', 'boots', 'coat', 'jacket', 'sweater', 'sweatshirt',
            'winter', 'gloves', 'hat', 'scarf', 'umbrella', 'raincoat',
            'dress', 'suit', 'blazer', 'jewelry', 'watch', 'handbag', 'purse',
            'wallet', 'sunglasses', 'belt', 'tie', 'fashion', 'designer',
            'accessory', 'makeup', 'cosmetics', 'perfume', 'cologne'
        ]
    },

    # Gifts (WANTS)
    Category.gifts: {
        'nwp': NWP.WANTS,
        'patterns': [
            'gifts', 'presents', 'gift', 'present',
            'gift', 'present', 'birthday', 'anniversary', 'wedding',
            'christmas', 'holiday', 'celebration', 'party', 'decoration',
            'flower', 'cake', 'balloon', 'wrap', 'gift card'
        ]
    },

    # Other (miscellaneous/general)
    Category.other: {
        'nwp': NWP.PLANNED,
        'patterns': [
            'other', 'misc',
        ]
    },

    # Bills (NEEDS)
    Category.bills: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'bills', 'bill', 'utilities', 'utility', 'electricity', 'heat',
            'mobile', 'phone', 'cell', 'internet', 'wifi',
            'subscription', 'streaming', 'service', 'subscribe', 'google', 'netflix', 'prime'
        ]
    },

    # Alcohol (WANTS)
    Category.alchogol: {
        'nwp': NWP.WANTS,
        'patterns': [
            'alcohol', 'beer', 'wine', 'vodka', 'whisky', 'rum', 'gin', 'liquor', 'spirits'
        ]
    },

    Category.xfer: {
        'nwp': NWP.TRANSACTION,
        'patterns': [
            'transfer', 'interac', 'etransfer', 'payment', 'send money',
            'receive money', 'money transfer', 'bank transfer', 'wire transfer',
            'paypal', 'venmo', 'cashapp', 'zelle',
            "mb-credit", "withdrawal", "bill payment",
        ]
    },

    Category.salary: {
        'nwp': None,
        'patterns': [
            'salary', 'income', 'paycheck', 'wage', 'earnings', "payroll"
        ]
    },

    Category.transportation: {
        'nwp': NWP.NEEDS,
        'patterns': [
            'transportation', 'bus', 'train', 'subway', 'metro',
            'taxi', 'uber', 'lyft', 'ride share', 'carpool',
            'gas', 'fuel', 'parking', 'toll', 'vehicle maintenance',
            'public transport', 'commute'
        ]
    },
}

RECIPIENTS_PRIMARY_RULES = {
    'Costco gas': 'costco gas',
}

RECIPIENTS = {
 'Best Buy': {'aliases': ['best buy', 'bestbuy'],
              'cat': Category.home,
              'contains': [],
              'nwt': NWP.WANTS,
              'rule': None},
 'Canadian Tire': {'aliases': ['canadian tire', "canadiantire"],
                   'cat': Category.home,
                   'contains': ["canadian tire"],
                   'nwt': NWP.WANTS,
                   'rule': None},
 'City of Waterloo': {'aliases': ['cityofwaterloo', 'city of waterloo'],
                      'cat': Category.bills,
                      'contains': [],
                      'nwt': NWP.REGULAR,
                      'rule': None},
    'Costco gas': {'aliases': ['costco gas'],
                     'cat': Category.auto_gas,
                     'contains': ['costco gas'],
    },
 'Costco': {'aliases': ['costco', "cosco", "cotsco"],
            'cat': Category.grocery,
            'contains': [],
            'nwt': NWP.NEEDS,
            'rule': [
                lambda amount: (Category.fun, NWP.WANTS) if amount < 20 else (None, None),
                lambda amount: (Category.other, NWP.PLANNED) if amount > 800 else (None, None)
            ]},
 'Decathlon': {'aliases': ['decathlon'],
               'cat': None,
               'contains': [],
               'nwt': None,
               'rule': None},
 'Enbridge': {'aliases': ['enbridge'],
              'cat': Category.bills,
              'contains': ["enbridge"],
              'nwt': NWP.REGULAR,
              'rule': None},
 'Enterprise': {'aliases': ['enterprise rent-a-car'],
                'cat': Category.transportation,
                'contains': [],
                'nwt': NWP.NEEDS,
                'rule': None},
 'Fongo': {'aliases': ['fongo'],
           'cat': Category.bills,
           'contains': [],
           'nwt': NWP.NEEDS,
           'rule': None},
 'Freedom': {'aliases': ['freedom mobile'],
             'cat': Category.bills,
             'contains': [],
             'nwt': None,
             'rule': None},
 'FreshCo': {'aliases': ['freshco'],
             'cat': Category.grocery,
             'contains': [],
             'nwt': None,
             'rule': None},
 'Goodness Me': {'aliases': ['goodness me'],
                 'cat': Category.grocery,
                 'contains': [],
                 'nwt': None,
                 'rule': None},
 'Google': {'aliases': ['google one'],
            'cat': Category.bills,
            'comment': 'Google One subscription',
            'contains': ['google'],
            'nwt': None,
            'rule': None},
 'Hospital': {'aliases': ['grand river hospital'],
              'cat': Category.health,
              'contains': ['hospital', 'clinic'],
              'nwt': None,
              'rule': None},
 'Ikea': {'aliases': ['ikea'],
          'cat': None,
          'contains': [],
          'nwt': None,
          'rule': [
                lambda amount: (Category.fun, NWP.WANTS) if amount < 40 else (None, None),
                lambda amount: (Category.home, NWP.NEEDS) if amount > 800 else (None, None)
            ]},
 'Interac': {'aliases': ['interac e-transfer'],
             'cat': Category.xfer,
             'contains': ['interac', 'etransfer', 'etransfer'],
             'nwt': None,
             'rule': None},
 'MTO': {'aliases': ['mto'],
         'cat': None,
         'contains': [],
         'nwt': None,
         'rule': None},
 "McDonald's": {'aliases': ["mcdonald's"],
                'cat': Category.fun,
                'contains': [],
                'nwt': None,
                'rule': None},
 'Metro Toronto': {'aliases': ['metro toronto'],
                   'cat': Category.fun,
                   'contains': [],
                   'nwt': None,
                   'rule': None},
 'Once Upon a Child': {'aliases': ['once upon a child'],
                       'cat': None,
                       'contains': [],
                       'nwt': None,
                       'rule': None},
 'OpenAI': {'aliases': ['chatgpt plus'],
            'cat': Category.bills,
            'contains': ['chatgpt', 'openai'],
            'nwt': None,
            'rule': None},
 'Parking': {'aliases': ['parking'],
             'cat': Category.auto,
             'contains': [],
             'nwt': None,
             'rule': None},
 'Shoppers': {'aliases': ['shoppers drug mart'],
              'cat': Category.grocery,
              'contains': ['shoppers'],
              'nwt': None,
              'rule': None},
 'Sport Chek': {'aliases': ['sport chek'],
                'cat': None,
                'contains': [],
                'nwt': None,
                'rule': None},
 'Sports': {'aliases': ['sports'],
            'cat': None,
            'contains': [],
            'nwt': None,
            'rule': None},
 'Staples': {'aliases': ['staples'],
             'cat': None,
             'contains': [],
             'nwt': None,
             'rule': None},
 'T&T': {'aliases': ['t&t supermarket'],
         'cat': Category.grocery,
         'contains': ['tnt', 't&t'],
         'nwt': None,
         'rule': None},
 'Tasty Deli': {'aliases': ['tasty deli'],
                'cat': Category.grocery,
                'contains': ['tasty', 'deli'],
                'contains': [],
                'nwt': None,
                'rule': None},
 'Temu': {'aliases': ['temu'],
          'cat': None,
          'contains': [],
          'nwt': None,
          'rule': None},
 'UPS': {'aliases': ['ups'],
         'cat': None,
         'contains': [],
         'nwt': None,
         'rule': None},
 'UPS Store': {'aliases': ['the ups store'],
               'cat': None,
               'contains': [],
               'nwt': None,
               'rule': None},
 'Uber': {'aliases': ['uber'],
          'cat': Category.auto,
          'contains': [],
          'nwt': None,
          'rule': None},
 "Vincenzo's": {'aliases': ["vincenzo's"],
                'cat': Category.grocery,
                'contains': [],
                'nwt': None,
                'rule': None},
 'Virgin': {'aliases': ['virgin plus'],
            'cat': None,
            'contains': ['virgin'],
            'nwt': None,
            'rule': None},
 'Walmart': {'aliases': ['walmart', "wlmrt", "wlmt"],
             'cat': Category.grocery,
             'contains': ["walmart", "wlmrt"],
             'nwt': NWP.NEEDS,
             'rule': None},
 'Waterloo Hydro': {'aliases': ['waterloo north hydro', 'waterloo hydro'],
                    'cat': Category.bills,
                    'contains': [],
                    'nwt': None,
                    'rule': None},
 'Zoup': {'aliases': ['zoup!'],
          'cat': None,
          'contains': [],
          'nwt': None,
          'rule': None},
    'Amazon': {'aliases': ['amazon', 'amazon.ca'],
"Internal transfer": {
    "aliases": ["customer transfer dr.", "deposit"],
    "cat": Category.xfer,
},
"Credit Card Bill Payment": {
    "aliases": ["crd. card bill payment", "payment thank you/paiemen t merci", "bill payment"],
    "cat": Category.xfer,
},
"Dolarama": {
    "aliases": ["larama"],
    "cat": Category.home,
},
"Carters": {
    "aliases": ["carters"],
    "contains": ["carters"],
    "cat": Category.kids,
},
"IBCR": {
    "aliases": ["ibcr"],
    "cat": Category.xfer,
    "contains": ["Interactive Brokers"],
},

###### INCOME #########
"Provincial Benefits": {
    "aliases": ["provincial payment"],
    "cat": Category.benefits,
}
}}


ALIAS_TO_RECIPIENT = {}
for recipient, data in RECIPIENTS.items():
    for alias in data['aliases']:
        ALIAS_TO_RECIPIENT[alias.lower()] = recipient
    ALIAS_TO_RECIPIENT[recipient.lower()] = recipient