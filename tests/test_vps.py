import pytest
import algorithms
import billing
import models
import vps

def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2

def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100

def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3

def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

# ---- my own tests below ----


# AI-assisted (ChatGPT): regression check.
def test_rounding_boundaries():
    assert billing.round_up_kg(4.01) == 5
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4


# AI-assisted (ChatGPT): regression check.
def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


# AI-assisted (ChatGPT): regression check.
def test_old_invoice_amounts():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980


# AI-assisted (ChatGPT): regression check.
@pytest.mark.parametrize("amount, expected", [(4999, 0), (5000, 5), (19999, 5), (20000, 10)])
def test_discount_thresholds(amount, expected):
    assert billing.discount_percent(amount) == expected


# AI-assisted (ChatGPT): regression check.
def test_separate_invoices():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]
    assert billing.add_line("Extra", 20, first) is first
    assert len(first) == 2


# AI-assisted (ChatGPT): regression check.
def test_invoice_total():
    assert billing.invoice_total([{"amount": 3000}, {"amount": 2500}]) == {
        "subtotal": 5500, "discount": 275, "gst": 940, "total": 6165
    }
    assert billing.invoice_total([{"amount": 4000}])["total"] == 4720
    assert billing.invoice_total([]) == {
        "subtotal": 0, "discount": 0, "gst": 0, "total": 0
    }
