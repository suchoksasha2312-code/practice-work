from dataclasses import dataclass


@dataclass
class Product:
    code: str
    name: str
    capacity: int
    rate: int
    ## початковий резерв має бути 0
    used: int = 0
## залишок це self.capacity - self.used
    def available(self):
        return self.capacity - self.used

    def charge(self):
        return self.used * self.rate

    def reserve(self, amount):
        if amount <= 0 or amount > self.available():
            return False
        self.used += amount
        return True

    def release(self, amount):
        if amount <= 0 or amount > self.used:
            return False
        self.used -= amount
        return True


class Store:
    def __init__(self):
        self.items = {}

    def add(self, record):
        if record.code in self.items:
            return False
        self.items[record.code] = record
        return True

    def find(self, code):
        return self.items.get(code)

    def all(self):
        return list(self.items.values())

##пропущено :
class OrderService:
    def __init__(self, store):
        self.store = store

    def register(self, code, name, capacity, rate):
        if not code or not name or capacity <= 0 or rate < 0:
            return False
        record = Product(code, name, capacity, rate)
        return self.store.add(record)

    def reserve(self, code, amount):
        record = self.store.find(code)
        if record is None:
            return False
        return record.reserve(amount)

    def release(self, code, amount):
        record = self.store.find(code)
        if record is None:
            return False
        return record.release(amount)

    def total_charge(self):
        total = 0
        for record in self.store.all():
            total += record.charge()
        return total

    def total_available(self):
        total = 0
        for record in self.store.all():
            total += record.available()
        return total

    def active(self):
        result = []
        for record in self.store.all():
            if record.used > 0:
                result.append(record)
        return result

    def expensive(self, minimum):
        result = []
        for record in self.store.all():
            if record.rate >= minimum:
                result.append(record)
        return result

    def busiest(self):
        best = None
        for record in self.store.all():
            if best is None or record.used > best.used:
                best = record
        return best

    def special(self):
        needed = 0
        for record in self.store.all():
            remaining = record.available()
            if remaining < 15:
                needed += 15 - remaining
        return needed

    def print_report(self):
        print("REPORT: Warehouse orders")
        for record in self.store.all():
            print(record.code, record.name, record.used,
                  record.available(), record.charge())
        print("Total charge:", self.total_charge())
        print("Available:", self.total_available())
        print("Active:", len(self.active()))
        print("Rate >= 40:", len(self.expensive(40)))
        print("Restock units:", self.special())
        best = self.busiest()
        if best is not None:
            print("Busiest:", best.code)


def show(label, success):
    print(label, "OK" if success else "REJECTED")


def main():
    store = Store()
    service = OrderService(store)
    show("Register A", service.register("A", "Monitor", 18, 120))
    show("Register B", service.register("B", "Keyboard", 25, 40))
    show("Register C", service.register("C", "Mouse", 30, 20))
    show("Duplicate A", service.register("A", "Duplicate", 1, 1))
    show("Invalid D", service.register("D", "Invalid", 0, 1))
    show("Reserve A", service.reserve("A", 10))
    show("Reserve B", service.reserve("B", 7))
    show("Over capacity", service.reserve("A", 18))
    show("Unknown", service.reserve("X", 1))
    show("Negative", service.reserve("B", -1))
    show("Release A", service.release("A", 4))
    show("Over release", service.release("B", 25))
    service.print_report()


if __name__ == "__main__":
    main()