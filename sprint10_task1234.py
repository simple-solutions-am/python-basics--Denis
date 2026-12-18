class MovieSession:
    def __init__(self, title, capacity):
        self.title = title
        self.capacity = capacity
        self.total_capacity = capacity
    def get_available(self):
        return self.capacity
    def can_book(self, count):
        if count <= self.capacity and count > 0:
            return True
        return False
    def book(self, count):
        if self.can_book(count):
            self.capacity -= count
            return True
        return False
    def refund(self, count):
        if count <= 0 or self.capacity + count > self.total_capacity:
            return False
        self.capacity += count
        return True

class Booking:
    def __init__(self, name, session, count):
        self.name = name
        self.session = session
        self.count = count
        self.active = False
    def confirm(self):
        if self.active:
            return False
        if self.session.book(self.count):
            self.active = True
            return True
        return False
    def cancel(self):
        if not self.active:
            return False
        if self.session.refund(self.count):
            self.active = False
            return True
        return False
    