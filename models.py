"""Parcel services and hub operations for Vaigai Parcel Service."""
import math
import re
from collections import Counter


class InvalidStatusError(Exception):
    """The parcel cannot make the requested status change."""


# AI-assisted (ChatGPT): validation and shared parcel behaviour.
class Parcel:
    service = None
    _next = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED",
    }

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS[0-9]{4}", parcel_id):
            raise ValueError("Parcel id must be VPS followed by four digits")
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")
        if type(weight_kg) not in (int, float) or not 0 < weight_kg <= 30:
            raise ValueError("Weight must be a number above 0 and at most 30 kg")
        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.history = ["BOOKED"]

    @property
    def status(self):
        return self.history[-1]

    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        raise NotImplementedError("Choose a parcel service")

    def advance(self):
        if self.status not in self._next:
            raise InvalidStatusError(f"Cannot advance from {self.status}")
        self.history.append(self._next[self.status])

    def mark_returned(self):
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(f"Cannot return from {self.status}")
        self.history.append("RETURNED")

    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return (f"{type(self).__name__}({self.parcel_id!r}, {self.destination!r}, "
                f"{self.weight_kg} kg, {self.status})")


# AI-assisted (ChatGPT): service pricing and factory.
class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


_SERVICES = {cls.service: cls for cls in (StandardParcel, ExpressParcel, FragileParcel)}


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    name = service.strip() if isinstance(service, str) else str(service)
    cls = _SERVICES.get(name.lower())
    if cls is None:
        raise ValueError(f"Unknown service: {name}")
    return cls(parcel_id, sender, destination, weight_kg)

class Hub:
    def __init__(self, name):
        self.name = name
        self._parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self._parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")
        self._parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self._parcels.get(parcel_id)

    def parcels_for(self, destination):
        return [p for p in self if p.destination == destination]

    def count_by_status(self):
        return dict(Counter(p.status for p in self))

    def total_revenue(self):
        return sum(p.charge() for p in self if p.status != "RETURNED")

    def __len__(self):
        return len(self._parcels)

    def __iter__(self):
        return iter(self._parcels.values())
