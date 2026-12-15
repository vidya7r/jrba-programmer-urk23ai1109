"""Task 2 pricing, lifecycle and hub checks."""
import pytest
from models import (StandardParcel, ExpressParcel, FragileParcel, Hub,
                    InvalidStatusError, make_parcel)


# AI-assisted (ChatGPT): pricing and validation checks.
@pytest.mark.parametrize("service,cls,weight,charge", [
    ("standard", StandardParcel, 2.5, 100),
    (" EXPRESS ", ExpressParcel, 0.8, 90),
    ("fragile", FragileParcel, 12, 305),
    ("standard", StandardParcel, 30, 640),
])
def test_price(service, cls, weight, charge):
    p = make_parcel("VPS1001", " A ", " B ", weight, service)
    assert type(p) is cls
    assert p.to_dict() == dict(parcel_id="VPS1001", sender="A", destination="B",
                               service=service.strip().lower(), weight_kg=weight, charge=charge)
    assert issubclass(FragileParcel, StandardParcel)


@pytest.mark.parametrize("change", [
    {"parcel_id": "VPS12"}, {"parcel_id": "VP1010"}, {"sender": " "},
    {"destination": ""}, {"service": "overnight"},
    *[{"weight_kg": w} for w in (0, -2, 30.5, True, "5", float("nan"))],
])
def test_invalid(change):
    args = dict(parcel_id="VPS1001", sender="A", destination="B", weight_kg=1,
                service="standard")
    with pytest.raises(ValueError):
        make_parcel(**(args | change))


# AI-assisted (ChatGPT): status and revenue checks.
@pytest.mark.parametrize("steps", [1, 2, 3])
def test_status(steps):
    p = StandardParcel("VPS1001", "A", "B", 1)
    with pytest.raises(InvalidStatusError):
        p.mark_returned()
    for _ in range(steps):
        p.advance()
    expected = ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"][:steps+1]
    if steps < 3:
        p.mark_returned()
        expected.append("RETURNED")
    with pytest.raises(InvalidStatusError):
        p.advance()
    with pytest.raises(InvalidStatusError):
        p.mark_returned()
    assert p.history == expected


def test_hub():
    hub = Hub("Tiruchirappalli")
    a = StandardParcel("VPS1001", "A", "Madurai", 2.5)
    b = ExpressParcel("VPS1002", "B", "Thanjavur", 0.8)
    c = FragileParcel("VPS1003", "C", "Madurai", 12)
    for parcel in (a, b, c):
        hub.add(parcel)
    assert len(hub) == 3 and list(hub) == [a, b, c]
    assert hub.parcels_for("Madurai") == [a, c]
    assert hub.find("VPS9999") is None and hub.find("VPS1002") is b
    with pytest.raises(ValueError, match="^Duplicate parcel id: VPS1002$"):
        hub.add(b)
    assert hub.total_revenue() == 495
    b.advance()
    b.mark_returned()
    assert hub.total_revenue() == 405
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}
