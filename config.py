# Orange County Pool Services Bot Configuration

# Test mode (True = bot won't contact real services)
TEST_MODE = True

# Business info
BUSINESS_NAME = "Orange County Pool Services"
BUSINESS_PHONE = "+17145835560"
BUSINESS_WEBSITE = "www.theocpoolguy.com"

# Price ranges
PRICE_RANGES = {
    "pump": "$2,000–$4,000",
    "heater": "$4,500–$7,000",
    "filter": "$1,200–$3,000",
    "light": "$1,000–$3,000",
    "green to clean": "$250–$2,000"
}

# Emergency keywords
EMERGENCY_KEYWORDS = [
    "leak", "leaking", "water pouring",
    "pump not running", "pump down",
    "green pool", "heater down"
]
