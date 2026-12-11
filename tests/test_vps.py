
import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel(
        "VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard"
    )
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

def test_chargeable_weight_uses_volumetric_when_higher():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5

def test_parse_amount_with_commas():
    assert billing.parse_amount("Rs 1,250") == 1250

def test_discount_thresholds():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10

def test_add_line_does_not_share_list_between_calls():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["description"] == "Parcel VPS1002"

def test_invoice_total_includes_first_line():
    result = billing.invoice_total([
        {"amount": 3000},
        {"amount": 2500},
    ])

    assert result["subtotal"] == 5500
    assert result["discount"] == 275
    assert result["gst"] == 940
    assert result["total"] == 6165