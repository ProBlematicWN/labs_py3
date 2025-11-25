from datetime import date, datetime

class PaymentMethod():
    CARD = "CARD"
    PAYPAL = "PAYPAL"
    BANK_TRANSFER = "BANK_TRANSFER"


class PaymentStatus():
    PENDING = "PENDING"
    PAID = "PAID"
    FAILED = "FAILED"


class StageType():
    FLIGHT = "FLIGHT"
    HOTEL = "HOTEL"
    EXCURSION = "EXCURSION"


class User:
    def __init__(self, id: int, name: str, email: str, password: str):
        self.id = id
        self.name = name
        self.email = email
        self.password = password

    def login(self):
        return
    def logout(self):
        return

class Agent(User):
    def createTour(self):
        return
    def editTour(self, t):
        return
    def viewClientBookings(self):
        return


class Administrator(User):
    def manageUsers(self):
        return
    def monitorSystem(self):
        return


class Client(User):
    def viewTours(self):
        return
    def makeBooking(self):
        return

class Tour:
    def __init__(self, id: int, title: str, description: str, price: float,
                 startDate: date, endDate: date):
        self.id = id
        self.title = title
        self.description = description
        self.price = price
        self.startDate = startDate
        self.endDate = endDate

    def addStage(self, s):
        return
    def editTour(self):
        return


class Stage:
    def __init__(self, id: int, type: StageType, location: str, durationDays: int):
        self.id = id
        self.type = type
        self.location = location
        self.durationDays = durationDays

    def getInfo(self) -> str:
        return


class Booking:
    def __init__(self, id: int, participants: int, options: str, date: datetime):
        self.id = id
        self.participants = participants
        self.options = options
        self.date = date

    def confirm(self):
        return
    def cancel(self):
        return


class Payment:
    def __init__(self, id: int, amount: float, method: PaymentMethod, status: PaymentStatus):
        self.id = id
        self.amount = amount
        self.method = method
        self.status = status

    def pay(self):
        return
    def refund(self):
        return


class Review:
    def __init__(self, id: int, rating: int, text: str):
        self.id = id
        self.rating = rating
        self.text = text

    def publish(self):
        return