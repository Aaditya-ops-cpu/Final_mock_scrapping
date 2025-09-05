from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["tenders_db"]
collection = db["tenders"]

# Clear existing tenders so we don’t get duplicates
collection.delete_many({})

sample_tenders = [
    {
        "tenderId": "tend_001",
        "sourceUrl": "https://example.gov.in/tenders/2025/infra/001",
        "country": "IN",
        "state": "Tamil Nadu",
        "region": "South India",
        "tenderDetails": {
            "referenceNumber": "TN/INFRA/2025/001",
            "title": "Construction of Smart City Command Centre",
            "issuingAuthority": "Greater Chennai Corporation",
            "procurementSummary": "Smart city control centre building",
            "categories": ["Infrastructure", "Smart City"],
            "tenderValue": 50000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-15T12:00:00Z",
                "closingDate": "2025-09-30T15:00:00Z",
                "openingDate": "2025-10-01T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_002",
        "sourceUrl": "https://example.gov.in/tenders/2025/infra/002",
        "country": "IN",
        "state": "Tamil Nadu",
        "region": "South India",
        "tenderDetails": {
            "referenceNumber": "TN/INFRA/2025/002",
            "title": "Road Expansion Project",
            "issuingAuthority": "Tamil Nadu Highways Department",
            "procurementSummary": "Expansion of NH road section",
            "categories": ["Infrastructure", "Roads"],
            "tenderValue": 25000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-20T12:00:00Z",
                "closingDate": "2025-10-10T15:00:00Z",
                "openingDate": "2025-10-15T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_003",
        "sourceUrl": "https://example.gov.in/tenders/2025/health/001",
        "country": "IN",
        "state": "Kerala",
        "region": "South India",
        "tenderDetails": {
            "referenceNumber": "KL/HEALTH/2025/001",
            "title": "Hospital Equipment Procurement",
            "issuingAuthority": "Kerala Health Department",
            "procurementSummary": "Supply of medical equipment",
            "categories": ["Healthcare", "Supplies"],
            "tenderValue": 10000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-09-01T12:00:00Z",
                "closingDate": "2025-09-25T15:00:00Z",
                "openingDate": "2025-09-28T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_004",
        "sourceUrl": "https://example.gov.in/tenders/2025/edu/001",
        "country": "IN",
        "state": "Karnataka",
        "region": "South India",
        "tenderDetails": {
            "referenceNumber": "KA/EDU/2025/001",
            "title": "Smart Classroom Setup",
            "issuingAuthority": "Karnataka Education Department",
            "procurementSummary": "Installation of smart classroom equipment",
            "categories": ["Education", "Technology"],
            "tenderValue": 8000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-09-05T12:00:00Z",
                "closingDate": "2025-09-30T15:00:00Z",
                "openingDate": "2025-10-05T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_005",
        "sourceUrl": "https://example.gov.in/tenders/2025/it/001",
        "country": "IN",
        "state": "Delhi",
        "region": "North India",
        "tenderDetails": {
            "referenceNumber": "DL/IT/2025/001",
            "title": "Data Centre Upgrade",
            "issuingAuthority": "Delhi IT Department",
            "procurementSummary": "Upgrade of existing data centre infrastructure",
            "categories": ["IT", "Infrastructure"],
            "tenderValue": 30000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-10T12:00:00Z",
                "closingDate": "2025-09-20T15:00:00Z",
                "openingDate": "2025-09-25T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_006",
        "sourceUrl": "https://example.gov.in/tenders/2025/water/001",
        "country": "IN",
        "state": "Maharashtra",
        "region": "West India",
        "tenderDetails": {
            "referenceNumber": "MH/WATER/2025/001",
            "title": "Water Treatment Plant Construction",
            "issuingAuthority": "Maharashtra Water Board",
            "procurementSummary": "Construction of new water treatment facility",
            "categories": ["Infrastructure", "Water"],
            "tenderValue": 45000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-12T12:00:00Z",
                "closingDate": "2025-09-22T15:00:00Z",
                "openingDate": "2025-09-27T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_007",
        "sourceUrl": "https://example.gov.in/tenders/2025/energy/001",
        "country": "IN",
        "state": "Gujarat",
        "region": "West India",
        "tenderDetails": {
            "referenceNumber": "GJ/ENERGY/2025/001",
            "title": "Solar Power Plant Installation",
            "issuingAuthority": "Gujarat Renewable Energy Department",
            "procurementSummary": "Setup of 50MW solar power plant",
            "categories": ["Energy", "Renewable"],
            "tenderValue": 60000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-25T12:00:00Z",
                "closingDate": "2025-09-28T15:00:00Z",
                "openingDate": "2025-10-02T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_008",
        "sourceUrl": "https://example.gov.in/tenders/2025/transport/001",
        "country": "IN",
        "state": "Uttar Pradesh",
        "region": "North India",
        "tenderDetails": {
            "referenceNumber": "UP/TRANSPORT/2025/001",
            "title": "Metro Rail Expansion",
            "issuingAuthority": "Lucknow Metro Corporation",
            "procurementSummary": "Expansion of metro rail lines",
            "categories": ["Transport", "Metro"],
            "tenderValue": 70000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-09-01T12:00:00Z",
                "closingDate": "2025-09-29T15:00:00Z",
                "openingDate": "2025-10-04T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_009",
        "sourceUrl": "https://example.gov.in/tenders/2025/agri/001",
        "country": "IN",
        "state": "Punjab",
        "region": "North India",
        "tenderDetails": {
            "referenceNumber": "PB/AGRI/2025/001",
            "title": "Irrigation System Modernization",
            "issuingAuthority": "Punjab Agriculture Department",
            "procurementSummary": "Modern irrigation system for farms",
            "categories": ["Agriculture", "Irrigation"],
            "tenderValue": 15000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-09-03T12:00:00Z",
                "closingDate": "2025-09-27T15:00:00Z",
                "openingDate": "2025-09-30T11:00:00Z"
            }
        }
    },
    {
        "tenderId": "tend_010",
        "sourceUrl": "https://example.gov.in/tenders/2025/railways/001",
        "country": "IN",
        "state": "Bihar",
        "region": "East India",
        "tenderDetails": {
            "referenceNumber": "BR/RAIL/2025/001",
            "title": "Railway Bridge Construction",
            "issuingAuthority": "Indian Railways",
            "procurementSummary": "Construction of a new railway bridge",
            "categories": ["Transport", "Railways"],
            "tenderValue": 90000000,
            "currency": "INR",
            "dates": {
                "publishedDate": "2025-08-28T12:00:00Z",
                "closingDate": "2025-09-24T15:00:00Z",
                "openingDate": "2025-09-29T11:00:00Z"
            }
        }
    }
]

collection.insert_many(sample_tenders)
print("Inserted 10 sample tenders successfully!")
