SAP_KB = {
    "401 unauthorized": (
        "Check destination credentials, OAuth token, "
        "client secret, role collection, and OData authentication."
    ),

    "cpi failure": (
        "Check CPI message monitoring, iFlow deployment status, "
        "certificates, and adapter configuration."
    ),

    "successfactors replication": (
        "Check employee replication job, middleware mapping, "
        "Compound Employee API, and permissions."
    ),

    "hana connection": (
        "Check HANA Cloud endpoint, IP allowlist, "
        "user privileges, and HDI container binding."
    ),
}


MOCK_STATUS = {
    "SAP BTP": "Running",
    "SAP Integration Suite / CPI": "Running",
    "SAP SuccessFactors": "Running",
    "SAP S/4HANA": "Running",
    "SAP HANA Cloud": "Running",
    "SAP Build Process Automation": "Running",
}