from dataclasses import dataclass


@dataclass
class Equipment:
    code: str
    name: str
    capacity: int
    rate: int
    used: int = 0
    ##на цьому рядку було пропущений знак - 
    def available(self):
        return self.capacity - self.used
    ##В цьому рядку пропущено *,і вартість має рахуватися від резерву,а не місткості
    def charge(self):
        return self.used * self.rate
    ##Логічний оператор має бути or,так код буде працювати,замість and пишемо or
    def reserve(self, amount):
        if amount <= 0 or amount > self.available():
            return False
        self.used += amount
        return True
    ##При скасуванні (release) резерв треба зменшувати
    def release(self, amount):
        if amount <= 0 or amount > self.used:
            return False
        self.used -= amount
        return True

## в self-item = [] сховише працює за ключем code,тому потрібен словник {},а не список []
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

##В def _init_ було пропущено по одному підкресленню з кожного боку
class RentalService:
    def __init__(self, store):
        self.store = store

    def register(self, code, name, capacity, rate):
        if not code or not name or capacity <= 0 or rate < 0:
            return False
        record = Equipment(code, name, capacity, rate)
        return self.store.add(record)
## в цьому рядку було пропущено двокрапку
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
##За умовою знижка 10% для резерву від 4 одиниць
    def special(self):
        discount = 0
        for record in self.store.all():
            if record.used >= 4:
                discount += record.charge() // 10
        return discount

    def print_report(self):
        print("REPORT: Equipment rental")
        for record in self.store.all():
            print(record.code, record.name, record.used,
                  record.available(), record.charge())
        print("Total charge:", self.total_charge())
        print("Available:", self.total_available())
        print("Active:", len(self.active()))
        print("Rate >= 20:", len(self.expensive(20)))
        print("Discount:", self.special())
        best = self.busiest()
        if best is not None:
            print("Busiest:", best.code)


def show(label, success):
    print(label, "OK" if success else "REJECTED")

##Замість none треба передати створене сховище RentalService(store)
def main():
    store = Store()
    service = RentalService(store)
    show("Register A", service.register("A", "Kayak", 10, 30))
    show("Register B", service.register("B", "Bike", 8, 20))
    show("Register C", service.register("C", "Tent", 6, 10))
    show("Duplicate A", service.register("A", "Duplicate", 1, 1))
    show("Invalid D", service.register("D", "Invalid", 0, 1))
    show("Reserve A", service.reserve("A", 6))
    show("Reserve B", service.reserve("B", 3))
    show("Over capacity", service.reserve("A", 10))
    show("Unknown", service.reserve("X", 1))
    show("Negative", service.reserve("B", -1))
    show("Release A", service.release("A", 2))
    show("Over release", service.release("B", 8))
    service.print_report()

##Має бути оператор порівняння == і подвійний підкреслений "__main__"
if __name__ == "__main__":
    main()