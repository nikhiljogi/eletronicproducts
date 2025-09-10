from odoo.tests.common import TransactionCase

class TestElectronicProducts(TransactionCase):

    def setUp(self):
        super().setUp()
        self.product = self.env['electronic.product'].create({
            'name': 'Test Mobile',
            'product_code': 'TM001',
            'category': 'mobile',
            'price': 15000,
            'stock_qty': 50
        })

    def test_product_availability(self):
        """Check if product availability is True when stock > 0"""
        self.assertTrue(self.product.is_available)

    def test_price_is_positive(self):
        """Ensure product price is greater than 0"""
        self.assertGreater(self.product.price, 0)
