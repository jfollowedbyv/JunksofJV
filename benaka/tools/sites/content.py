"""Everything the five designs say. Facts come from the live site and "Sri Benaka Electricals Profile.pdf".
Edit here once and rebuild: all five designs pick it up."""

SITE = "Benaka Infrasolutions"
PHONE = "99450 09694"
TEL = "+919945009694"
WA = "https://wa.me/919945009694"
EMAIL = "ganesh@benakaelectricals.com"
ADDRESS = ["No. 285, 1st Cross, BHCS Layout", "Chikkalasandra, Uttarahalli", "Bengaluru 560&nbsp;061"]
MAP = "https://www.google.com/maps/search/?api=1&query=No.+285+1st+Cross+BHCS+Layout+Chikkalasandra+Uttarahalli+Bengaluru+560061"
HOURS = "Mon to Sat, 9:30 AM to 6:00 PM"

# key, nav label, folder ("" = root)
NAV = [("home", "Home", ""), ("about", "About Us", "about-us"), ("service", "Our Service", "our-service"),
       ("work", "Our Work", "our-work"), ("clients", "Clientele", "clientele"), ("contact", "Contact Us", "contact-us")]

META = {
    "home": ("Electrical and IT contractor in Bengaluru", "Electrical, IT and infrastructure contracting for homes, offices, hotels and factories in Bengaluru since 2004."),
    "about": ("About Us", "An engineering, procurement and contracting company serving public and private companies since 2004."),
    "service": ("Our Service", "IT set-up, residential, commercial, hospitality, factory and industrial electrical work, plus system design and load calculation."),
    "work": ("Our Work", "Commercial interiors, hospitality, warehouses and factories wired and lit by Benaka."),
    "clients": ("Clientele", "Completed projects for Swiggy, Siemens, Accenture, Thales, Diageo, Schneider Electric, Decathlon and more."),
    "contact": ("Contact Us", "Get a free quote in under 24 hours. Call 99450 09694 or visit us in Uttarahalli, Bengaluru."),
}

# key, name, one line, full text, photo, alt, what it includes, icon
SERVICES = [
    ("it", "IT set-up", "Networks, servers and security systems, installed and configured.",
     "We design the network, install the equipment and configure it, so homes and businesses stay connected from the first day.",
     "network-rack", "Structured network cabling in a server rack",
     ["Network design", "Equipment installation", "Servers and security systems", "CCTV and access control"], "ph-network"),
    ("residential", "Residential", "Wiring, lighting, repairs and smart home integration.",
     "New wiring, lighting, repairs and smart home integration, built to local regulations and planned around how you use each room.",
     "work-lounge", "Lounge with pendant and ceiling lighting",
     ["Wiring and lighting", "Panel upgrades", "Safety inspections", "Home automation"], "ph-house-line"),
    ("commercial", "Commercial", "Lighting design, wiring and maintenance for workplaces.",
     "Lighting design, reliable wiring and planned maintenance that keep offices and shops efficient and compliant with industry standards.",
     "work-floor", "Office floor with feature lighting",
     ["Lighting design", "Office and retail wiring", "Facade lighting", "Maintenance"], "ph-buildings"),
    ("hospitality", "Hospitality", "Lighting, kitchen equipment and HVAC for hotels and restaurants.",
     "Lighting design, kitchen equipment wiring and HVAC installation for hotels, pubs, restaurants and resorts, planned around the guest.",
     "work-bar", "Bar counter with feature lighting",
     ["Lighting design", "Kitchen equipment wiring", "HVAC installation", "Networking"], "ph-martini"),
    ("factory", "Factory", "Machinery wiring and power distribution.",
     "Installation and maintenance of electrical systems for manufacturing, with machinery wiring and power distribution planned to minimise downtime.",
     "switchgear", "Switchgear in a factory panel room",
     ["Machinery wiring", "Power distribution", "Switchgear and panels", "Maintenance"], "ph-factory"),
    ("industrial", "Industrial", "High-voltage systems and automation.",
     "High-voltage systems and automation for industrial facilities, with the reliability and safety compliance their operations depend on.",
     "warehouse-lighting", "Warehouse lit by high-bay LED fittings",
     ["High-voltage systems", "Automation", "High-bay lighting", "Safety compliance"], "ph-warehouse"),
]

CAPS = [("Electrical low voltage", "ph-plug"), ("High voltage system design", "ph-lightning"), ("Lighting layouts", "ph-lamp-pendant"),
        ("Electrical system design", "ph-circuitry"), ("Substation layout", "ph-blueprint"), ("Load calculation", "ph-gauge")]

# The life cycle from the company profile
LIFECYCLE = [("System design", "Layouts planned for efficient power use, with room to grow."),
             ("Engineering", "Load calculations, single-line diagrams and substation layouts."),
             ("Procurement", "Certified materials, competitively priced."),
             ("Contracting", "Installation to standard codes, on schedule."),
             ("Operations and maintenance", "Upkeep and rapid support after handover.")]

PROCESS = [("Tell us what you need", "Call, WhatsApp or send the form. A short description is enough to begin.", "ph-phone-call"),
           ("Free quote in 24 hours", "We assess the job and send a clear, itemised estimate.", "ph-receipt"),
           ("Design and install", "Our team plans the layout and installs it to standard codes, on schedule.", "ph-wrench"),
           ("Tested handover", "Every circuit is checked before we hand over, with support afterwards.", "ph-shield-check")]

FAQ = [("What types of electrical installation do you do?", "Wiring systems, lighting, HVAC, smart home devices, networking and backup generators, each planned to your needs and to safety standards."),
       ("How long will my project take?", "It depends on the scope. We give you a timeline with your quote, after the consultation."),
       ("How can I tell if my electrical system needs an upgrade?", "Frequent breaker trips, flickering lights, an outdated panel, or relying on several extension cords are all signs it is time."),
       ("Why does professional installation matter?", "It keeps you compliant with safety regulations, reduces electrical hazards and helps you avoid costly repairs later."),
       ("How do I book an appointment?", f"Call {PHONE} or send the form on the contact page and we will call you back.")]

QUOTES = [("Their commitment to quality and attention to detail were evident throughout the project.", "Priya Desai", "Store Manager, Decathlon"),
          ("We appreciate their flexibility and efficiency in meeting our requirements.", "Priya Desai", "Store Manager, Decathlon")]

PROMISES = [("Safety checked", "Every installation is tested against code before we hand it over.", "ph-shield-check"),
            ("Rapid support", "Reach us any time. We are available 24/7.", "ph-lightning"),
            ("Balanced supply", "Loads are planned and distributed so your systems run stable.", "ph-scales")]

MISSION = "To execute electrical work with the latest technology, on schedule and at a competitive price, and to keep improving in technology, quality, safety and customer satisfaction."

# photo, alt, caption, sector key
WORK = [("work-lounge", "Lounge with rattan pendant lights", "Commercial interior, lounge", "commercial"),
        ("warehouse-lighting", "Warehouse with high-bay lighting", "Industrial lighting, warehouse", "industrial"),
        ("work-bar", "Bar counter with feature lighting", "Hospitality, bar and dining", "hospitality"),
        ("switchgear", "Switchgear panel room", "Factory, LT panel room", "factory"),
        ("work-cafe", "Cafe with globe pendant lights", "Commercial interior, cafe", "commercial"),
        ("factory-dock", "Factory loading dock with strip lighting", "Factory, loading dock", "factory"),
        ("work-floor", "Open office floor with accent lighting", "Commercial interior, open floor", "commercial"),
        ("network-rack", "Structured cabling in a rack", "IT set-up, network rack", "it")]

# ---- Project record, from the profile PDF ----
# name, type of project, work, worked with, location, group
O, L, H, P, R, B = "Offices", "Labs and data centres", "Hospitality", "Healthcare and pharma", "Retail and showrooms", "Buildings and other"
GROUPS = [O, L, H, P, R, B]
E, EN, ENC = "Electrical", "Electrical and networking", "Electrical, networking, CCTV and access control"
BLR = "Bengaluru"
SYS = "SYS.N Consultancy Pvt Ltd"
PROJECTS = [
    ("Swiggy", "Office", E, "V3 Intrex", BLR, O),
    ("Smart Work", "Office", E, "ICIPL", BLR, O),
    ("BHIVE Platinum", "Office", E, "ICIPL", BLR, O),
    ("India-1", "Office", E, "Elmechs", BLR, O),
    ("Yaakay", "Hotel (pub)", EN, "Vruddhi", BLR, H),
    ("GMIT Admin Block", "Office", EN, "ICIPL", "Davanagere", O),
    ("Siemens", "Office", EN, "ICIPL", BLR, O),
    ("315 Work Avenue, Shriram Finance", "Office", E, "315 Work Avenue", BLR, O),
    ("315 Work Avenue, C & A", "Office", E, "315 Work Avenue", BLR, O),
    ("Jollygunj", "Hotel (pub)", EN, "Vruddhi", BLR, H),
    ("Diageo", "Office (lab)", E, "JLL / ICIPL", BLR, L),
    ("Gold Plus Float Glass Pvt Ltd", "Corporate office", ENC, "ICIPL", "Sankeshwar, Belgam", O),
    ("Gold Plus Float Glass Pvt Ltd", "Guest house", E, "ICIPL", "Sankeshwar, Belgam", H),
    ("Schneider Electric", "Lab", E, "Elmechs", BLR, L),
    ("Medreich", "Pharmaceutical", E, "Direct", BLR, P),
    ("Thales Lab", "Aviation lab 2", EN, "SYS.N Construction Pvt Ltd", BLR, L),
    ("GMIT University", "Office", ENC, "ICIPL", "Davanagere", O),
    ("Accenture BDC7-A", "Yoga and gym", E, "ICIPL", BLR, B),
    ("Southern Star", "Hotel", E, "Direct", BLR, H),
    ("Openmynz", "Office", E, "Adelite / ICIPL", BLR, O),
    ("Ciena Systems India Pvt Ltd", "Office", E, SYS, BLR, O),
    ("Thales Lab", "Aviation lab 1", EN, SYS, BLR, L),
    ("Sandvik", "Office", EN, "JLL / ICIPL", BLR, O),
    ("BVC Malleshwaram", "Office", E, "Elmechs", BLR, O),
    ("IITPL (cath lab manufacturer)", "Office", EN, SYS, BLR, O),
    ("Thales", "Data centre", E, SYS, BLR, L),
    ("Myntra", "Terrace work", E, "Exotic", BLR, B),
    ("Vaishnavi Tech Square", "Commercial building", "External and facade lighting", "Goji's", "", B),
    ("Vaishnavi Silicon Terrace", "Commercial building", "External and facade lighting", "Goji's", BLR, B),
    ("Biocon", "Pharmaceuticals", "Access control", "Technocrats", "", P),
    ("Glen Tree", "Office", E, "Elmechs", BLR, O),
    ("Table Space", "Office", E, "", "", O),
    ("BMC Software India Pvt Ltd", "Office", E, "", BLR, O),
    ("Royal Oak Furniture", "Corporate office", E, "", BLR, O),
    ("Studio Plus Consultancy Services LLP", "Corporate office", EN, "", BLR, O),
    ("Apollo Cradle", "Hospital", E, "", BLR, P),
    # Retail, showrooms and other projects
    ("Complete Entertainment Exchange (CEX)", "Retail showroom", E, "", BLR, R),
    ("Decathlon", "Sports showroom", E, "", BLR, R),
    ("Defa Lighting Solutions Pvt Ltd", "Lighting showroom", E, "", BLR, R),
    ("Royal Oak Furniture", "Furniture showroom", E, "", BLR, R),
    ("Studio Plus Consultancy Services LLP", "Lighting showroom", E, "", BLR, R),
    ("Goji's Life Style", "Lighting showroom", E, "", "Coimbatore", R),
    ("Private residence", "Home automation", E, "", BLR, B),   # homeowner's name left out on purpose
    ("Rail Wheel Factory (RWF)", "Government project", E, "", BLR, B),
]
ONGOING = [("Hitachi", "Factory", E, "ICIPL", "Mysore"),
           ("KST, Cessna Business Park", "Office", E, "ICIPL", BLR),
           ("Pine Labs", "Office", E, "V3 Intrex", BLR)]
DONE = len(PROJECTS)
CLIENTS = ["Swiggy", "Siemens", "Accenture", "Schneider Electric", "Thales", "Diageo", "Decathlon", "Myntra", "Sandvik", "Biocon", "BMC Software", "Ciena", "Table Space", "Apollo Cradle"]
