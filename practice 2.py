from dataclasses import dataclass


@dataclass
class EventEntry:
    code: str
    name: str
    capacity: int
    rate: int
    used: int = 0
##Залишок це різниця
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

##має бути словник {}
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

##має бути __init__
class BookingService:
    def __init__(self, store):
        self.store = store

    def register(self, code, name, capacity, rate):
        if not code or not name or capacity <= 0 or rate < 0:
            return False
        record = EventEntry(code, name, capacity, rate)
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
##початкове значення суми має бути 0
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
##if record.used == пропущено : і активні події мають ненульвий резерв
    def active(self):
        result = []
        for record in self.store.all():
            if record.used > 0:
                result.append(record)
        return result
##за умовою тариф не нижче порога
    def expensive(self, minimum):
        result = []
        for record in self.store.all():
            if record.rate >= minimum:
                result.append(record)
        return result
##if best is None or record.used < best.used ми шукаємо найбільший резерв,тому ми міняємо знак < на >
    def busiest(self):
        best = None
        for record in self.store.all():
            if best is None or record.used > best.used:
                best = record
        return best
##ділити треба на місткість record.capacity,і умова щонайменше 50% означає >= 50
    def special(self):
        count = 0
        for record in self.store.all():
            percent = record.used * 100 // record.capacity
            if percent >= 50:
                count += 1
        return count

    def print_report(self):
        print("REPORT: Event booking")
        for record in self.store.all():
            print(record.code, record.name, record.used,
                  record.available(), record.charge())
        print("Total charge:", self.total_charge())
        print("Available:", self.total_available())
        print("Active:", len(self.active()))
        print("Rate >= 50:", len(self.expensive(50)))
        print("Popular events:", self.special())
        best = self.busiest()
        if best is not None:
            print("Busiest:", best.code)


def show(label, success):
    print(label, "OK" if success else "REJECTED")


def main():
    store = Store()
    service = BookingService(store)
    show("Register A", service.register("A", "Concert", 24, 90))
    show("Register B", service.register("B", "Workshop", 16, 50))
    show("Register C", service.register("C", "Lecture", 12, 30))
    show("Duplicate A", service.register("A", "Duplicate", 1, 1))
    show("Invalid D", service.register("D", "Invalid", 0, 1))
    show("Reserve A", service.reserve("A", 12))
    show("Reserve B", service.reserve("B", 8))
    show("Over capacity", service.reserve("A", 24))
    show("Unknown", service.reserve("X", 1))
    show("Negative", service.reserve("B", -1))
    show("Release A", service.release("A", 3))
    show("Over release", service.release("B", 16))
    service.print_report()

##має бути if __name__ == "__main__"
if __name__ == "__main__":
    main()