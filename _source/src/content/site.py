"""Site-wide facts. Change contact details here once; every page picks them up."""

# robo-line.com is only the web address; the brand stays IGA Lines everywhere on the site.
DOMAIN = "https://robo-line.com"
NAME = "IGA Lines"
NAME_AR = "خطوط نمو الذكاء الآلي"
TAGLINE = "حلول ذكية. نمو آلي."
SUMMARY = ("IGA Lines توفّر مكائن بيع ذاتي جديدة في السعودية: الورد والباقات، وغزل البنات، "
           "والآيس كريم، ومشروبات البروتين، والعصير الطازج.")

PHONE_E164 = "+966559897783"
PHONE_DISPLAY = "+966 55 989 7783"
WHATSAPP = "966559897783"
EMAIL = "info@robo-line.com"

UPDATED_ISO = "2026-10-19"
UPDATED_AR = "19 أكتوبر 2026"
YEAR = 2026

# Caption shown under every illustrative machine image.
IMAGE_NOTE = "صورة تصورية بهوية IGA Lines؛ يختلف الجهاز الفعلي حسب الموديل والتجهيز."

# Order here is the order in the nav, footer and home page.
# Only the categories listed here are built and shown on the site.
CATEGORY_ORDER = ["vending-machines"]
# Hidden since 28 Nov 2026 (content kept in content/*.py). To show one again, move it back into
# CATEGORY_ORDER above and restore the multi-category wording in SUMMARY and content/home.py.
HIDDEN_CATEGORIES = ["packaging-machines", "recycling-lines", "car-wash"]
