from dataclasses import dataclass


@dataclass
class Resource:
    code: str
    name: str
    capacity: int
    rate: int
    used: int = 0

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


class AllocationService:
    def __init__(self, store):
        self.store = store

    def register(self, code, name, capacity, rate):
        if not code or not name or capacity <= 0 or rate < 0:
            return False
        record = Resource(code, name, capacity, rate)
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
        units = 0
        for record in self.store.all():
            available = record.available()
            if record.rate == 0:
                units += available
            else:
                affordable = 50 // record.rate
                units += min(available, affordable)
        return units

    def print_report(self):
        print("REPORT: Cloud allocation")
        for record in self.store.all():
            print(record.code, record.name, record.used,
                  record.available(), record.charge())
        print("Total charge:", self.total_charge())
        print("Available:", self.total_available())
        print("Active:", len(self.active()))
        print("Rate >= 8:", len(self.expensive(8)))
        print("Affordable units:", self.special())
        best = self.busiest()
        if best is not None:
            print("Busiest:", best.code)


def show(label, success):
    print(label, "OK" if success else "REJECTED")


def main():
    store = Store()
    service = AllocationService(store)
    show("Register A", service.register("A", "Compute", 32, 15))
    show("Register B", service.register("B", "Storage", 40, 8))
    show("Register C", service.register("C", "Network", 20, 5))
    show("Duplicate A", service.register("A", "Duplicate", 1, 1))
    show("Invalid D", service.register("D", "Invalid", 0, 1))
    show("Reserve A", service.reserve("A", 18))
    show("Reserve B", service.reserve("B", 12))
    show("Over capacity", service.reserve("A", 32))
    show("Unknown", service.reserve("X", 1))
    show("Negative", service.reserve("B", -1))
    show("Release A", service.release("A", 5))
    show("Over release", service.release("B", 40))
    service.print_report()


if __name__ == "__main__":
    main()