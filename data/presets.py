"""
data/presets.py — 12 realistic FINN workflow presets across all departments
"""

PRESET_WORKFLOWS = {
    "Onboarding": {
        "label": "New Subscription Onboarding",
        "category": "Customer Journey",
        "icon": "🚗",
        "description": "End-to-end signup from car selection to delivery",
        "steps": 8,
        "workflow": (
            "Customer selects car model and subscription term on FINN website "
            "→ System sends document upload link via email "
            "→ Agent manually checks ID photo and driver's licence against 5 separate data sources, taking ~15 minutes per check "
            "→ Finance team manually runs credit check using third-party portal "
            "→ Agent manually activates insurance policy in insurer portal "
            "→ Operations team schedules delivery with logistics partner by email "
            "→ Agent sends welcome email with delivery slot and car details "
            "→ Agent logs all onboarding steps in internal spreadsheet"
        ),
    },
    "Damage": {
        "label": "Damage Claim Handling",
        "category": "Customer Journey",
        "icon": "🔧",
        "description": "From customer damage report to repair completion",
        "steps": 7,
        "workflow": (
            "Customer submits damage report via FINN portal with photos "
            "→ Agent manually reviews claim and checks insurance policy in internal system "
            "→ Agent phones repair shop partner to check availability and book appointment "
            "→ Agent sends confirmation email to customer with repair date and details "
            "→ Agent manually updates claim status and repair ETA in CRM "
            "→ Repair shop completes work and agent manually closes claim ticket "
            "→ Manager reviews open claims report weekly in spreadsheet"
        ),
    },
    "Support": {
        "label": "Customer Support Ticket",
        "category": "Customer Journey",
        "icon": "💬",
        "description": "Inbound query from first contact to resolution",
        "steps": 7,
        "workflow": (
            "Customer contacts FINN support via phone or chat with subscription question "
            "→ Agent manually looks up customer account in CRM "
            "→ Agent searches knowledge base manually for relevant policy or FAQ answer "
            "→ Agent resolves simple queries verbally or escalates complex ones to specialist team "
            "→ Specialist investigates and updates internal notes "
            "→ Agent follows up with customer via email to confirm resolution "
            "→ Manager reviews ticket resolution log weekly for quality control"
        ),
    },
    "Renewal": {
        "label": "Subscription Renewal Outreach",
        "category": "Customer Journey",
        "icon": "🔄",
        "description": "Proactive retention of subscribers nearing contract end",
        "steps": 8,
        "workflow": (
            "Operations team runs manual report to flag subscriptions ending within 90 days "
            "→ Agent manually creates outreach list in spreadsheet "
            "→ Agent phones each customer individually to discuss renewal options "
            "→ Agent manually logs interest level and preferred next car in spreadsheet "
            "→ If interested, agent manually prepares personalised renewal offer in email "
            "→ Customer confirms or declines verbally "
            "→ Agent updates contract status manually in system "
            "→ Finance issues updated invoice manually"
        ),
    },
    "Swap": {
        "label": "Mid-Contract Car Swap",
        "category": "Customer Journey",
        "icon": "🔁",
        "description": "Customer switching to a different car mid-subscription",
        "steps": 10,
        "workflow": (
            "Customer calls support or submits swap request via portal "
            "→ Agent manually checks current contract terms and remaining months in CRM "
            "→ Agent manually checks vehicle availability inventory spreadsheet "
            "→ Agent calculates price difference and new monthly rate manually in Excel "
            "→ Agent emails customer with swap options and new pricing "
            "→ Customer selects new car and confirms verbally or by email "
            "→ Agent manually updates contract in system and cancels old insurance "
            "→ Agent activates new insurance policy manually in insurer portal "
            "→ Operations schedules pickup of old car and delivery of new car via email to logistics partner "
            "→ Agent sends calendar invite and confirmation email to customer"
        ),
    },
    "Delivery": {
        "label": "Vehicle Delivery Coordination",
        "category": "Fleet & Operations",
        "icon": "🚚",
        "description": "Logistics from warehouse to customer doorstep",
        "steps": 10,
        "workflow": (
            "New car arrives at FINN partner lot and agent manually logs VIN in spreadsheet "
            "→ Agent manually checks pre-delivery inspection checklist on paper form "
            "→ Agent registers vehicle in FINN internal system and updates status "
            "→ Agent manually assigns delivery driver from roster spreadsheet "
            "→ Agent phones driver to confirm delivery slot and customer address "
            "→ Driver picks up car and calls customer to confirm ETA "
            "→ If customer unavailable agent manually reschedules in system and calls driver again "
            "→ Driver delivers car and customer signs paper handover document "
            "→ Agent scans and uploads signed document to shared drive manually "
            "→ Agent updates delivery status to complete in CRM"
        ),
    },
    "Maintenance": {
        "label": "Scheduled Maintenance Booking",
        "category": "Fleet & Operations",
        "icon": "🛠",
        "description": "Routine service scheduling for active fleet vehicles",
        "steps": 9,
        "workflow": (
            "FINN system flags vehicle due for service based on mileage or date threshold "
            "→ Agent manually identifies the subscriber and looks up their location "
            "→ Agent searches for nearest approved partner garage in internal directory "
            "→ Agent phones garage to check availability and book appointment slot "
            "→ Agent emails customer with garage address, appointment time, and service details "
            "→ Customer brings car to garage or agent arranges courtesy pickup "
            "→ Garage completes service and phones agent to confirm completion "
            "→ Agent manually updates service record in vehicle tracking spreadsheet "
            "→ Agent emails customer confirming car is ready for collection"
        ),
    },
    "Fleet Tracking": {
        "label": "Daily Fleet Status Report",
        "category": "Fleet & Operations",
        "icon": "📍",
        "description": "15 operators tracking 20,000+ cars across 3 systems daily",
        "steps": 8,
        "workflow": (
            "Fleet manager starts daily by pulling vehicle status report from 3 separate systems manually "
            "→ Operator manually cross-checks cars flagged as in-transit against logistics partner portal "
            "→ Operator phones logistics partner for cars overdue by more than 24 hours "
            "→ Operator manually updates status of each delayed vehicle in master spreadsheet "
            "→ Operator phones customers whose delivery is delayed to inform them of new ETA "
            "→ Manager manually compiles daily fleet summary by copy-pasting rows in Excel "
            "→ Manager emails fleet summary report to operations team and executives "
            "→ Finance team manually extracts utilisation data from spreadsheet for billing reconciliation"
        ),
    },
    "Return": {
        "label": "End-of-Contract Vehicle Return",
        "category": "Fleet & Operations",
        "icon": "🏁",
        "description": "Full return process when subscription term ends",
        "steps": 9,
        "workflow": (
            "System flags contract ending in 14 days and agent manually adds to return queue "
            "→ Agent phones customer to confirm return date and pickup address "
            "→ Agent manually books return driver in logistics spreadsheet "
            "→ Driver collects vehicle and completes paper inspection form on-site "
            "→ Driver phones agent to report any damage found during inspection "
            "→ Agent manually logs damage in CRM and calculates excess charge from pricing table in Excel "
            "→ Agent emails customer with inspection result and any excess charge invoice "
            "→ Finance team manually processes charge or refund in billing system "
            "→ Agent marks contract as closed in CRM and archives customer file"
        ),
    },
    "Billing": {
        "label": "Monthly Billing & Invoice Run",
        "category": "Finance & Billing",
        "icon": "💶",
        "description": "End-to-end monthly billing cycle for all active subscribers",
        "steps": 9,
        "workflow": (
            "Finance team manually exports all active subscriptions from CRM at month-end "
            "→ Analyst manually calculates mileage overage charges by comparing odometer readings in spreadsheet "
            "→ Analyst manually applies discount codes and promotional credits one by one "
            "→ Analyst cross-checks insurance premiums against insurer invoices manually "
            "→ Finance manager reviews invoice batch for errors before sending "
            "→ Agent manually uploads invoice PDFs to each customer account in portal "
            "→ System sends invoice email but payment status must be checked manually next day "
            "→ Agent manually flags failed payments and calls customers with outstanding balances "
            "→ Finance logs all payments in accounting system manually"
        ),
    },
    "Winback": {
        "label": "Churned Customer Win-Back",
        "category": "Marketing & Retention",
        "icon": "🎯",
        "description": "Re-engaging former subscribers with targeted outreach",
        "steps": 9,
        "workflow": (
            "Marketing analyst manually exports list of subscribers who cancelled in last 6 months "
            "→ Analyst manually filters out customers who complained or had disputes "
            "→ Analyst segments list by car preference and contract duration in Excel "
            "→ Copywriter manually writes personalised email variants for each segment "
            "→ Manager reviews and approves email content manually "
            "→ Marketing ops manually uploads list to email tool and schedules campaign "
            "→ Agents phone high-value former customers individually with personalised offers "
            "→ Agent manually logs call outcome and interest level in spreadsheet "
            "→ Manager compiles campaign results report manually one week after campaign ends"
        ),
    },
    "HR Onboarding": {
        "label": "New Employee Onboarding",
        "category": "HR & Internal",
        "icon": "👤",
        "description": "From offer acceptance to Day 1 productive employee",
        "steps": 9,
        "workflow": (
            "HR receives signed offer letter and manually creates employee record in HR system "
            "→ HR manually emails IT team to request laptop and tool access setup "
            "→ IT manually creates accounts for Slack, Notion, CRM, Google Workspace one by one "
            "→ HR manually prepares welcome pack and prints office access card "
            "→ Manager manually schedules onboarding meetings in Google Calendar for first week "
            "→ HR emails new employee with first-day instructions and building access code "
            "→ On Day 1 HR manually walks new hire through compliance documents and gets signatures "
            "→ HR scans signed documents and uploads to employee folder in Google Drive manually "
            "→ HR manually sends 30-day check-in calendar invite and reminder to manager"
        ),
    },
}

CATEGORIES = {
    "Customer Journey":      ["Onboarding", "Damage", "Support", "Renewal", "Swap"],
    "Fleet & Operations":    ["Delivery", "Maintenance", "Fleet Tracking", "Return"],
    "Finance & Billing":     ["Billing"],
    "Marketing & Retention": ["Winback"],
    "HR & Internal":         ["HR Onboarding"],
}
