{
    "name": "Electronic Products",
    "version": "1.0",
    "category": "Electronics",
    "summary": "Manage Electronic Products Inventory",
    "description": "Custom module to manage electronic products, stock, and pricing.",
    "author": "Nikhil Jogi",
    "depends": ["base", "product"],
    "data": [
        "security/ir.model.access.csv",
        "security/electronic_product_security.xml",
        "views/electronic_product_views.xml",
        "data/electronic_product_data.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
