from odoo import models, fields, api

class ElectronicProduct(models.Model):
    _name = "electronic.product"
    _description = "Electronic Product"

    name = fields.Char(string="Product Name", required=True)
    product_code = fields.Char(string="Product Code", required=True)
    category = fields.Selection([
        ("mobile", "Mobile"),
        ("laptop", "Laptop"),
        ("tv", "Television"),
        ("accessory", "Accessory"),
    ], string="Category", required=True)
    price = fields.Float(string="Price", required=True)
    stock_qty = fields.Integer(string="Stock Quantity", default=0)
    description = fields.Text(string="Description")

    is_available = fields.Boolean(string="Available", compute="_compute_availability")

    @api.depends("stock_qty")
    def _compute_availability(self):
        for record in self:
            record.is_available = record.stock_qty > 0
