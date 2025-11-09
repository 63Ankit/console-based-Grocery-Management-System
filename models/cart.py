class Cart:
    def __init__(self):
        self.items = {}  # item_id: quantity

    def add_item(self, item_id, quantity):
        self.items[item_id] = self.items.get(item_id, 0) + quantity

    def remove_item(self, item_id):
        if item_id in self.items:
            del self.items[item_id]

    def view_cart(self):
        return self.items                                       

