"""CLI checks for Task 3."""
import json
import pytest
import vps


# AI-assisted (ChatGPT): check exact output and exported data.
def test_summary(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert capsys.readouterr().out == (
        "Valid bookings: 11\nRejected rows: 7\nTotal charge: Rs 2085\n"
        "By service: express=4, fragile=3, standard=4\n"
    )


def test_export(tmp_path, capsys):
    path = tmp_path / "nested" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(path)]) == 0
    assert capsys.readouterr().out == f"Wrote {path} (11 parcels)\n"
    report = json.loads(path.read_text(encoding="utf-8"))
    assert report["valid_count"] == len(report["parcels"]) == 11
    assert report["total_charge"] == 2085
    assert [r["line"] for r in report["rejected"]] == [5, 9, 10, 12, 13, 18, 20]
    assert all(r["reason"] for r in report["rejected"])
    assert report["parcels"][0]["parcel_id"] == "VPS1001"
    assert report["parcels"][0]["charge"] == 100
    assert report["parcels"][2]["sender"] == "Arul Pharma"
    assert report["parcels"][-1]["parcel_id"] == "VPS1016"


# AI-assisted (ChatGPT): check route results, error streams and custom roads.
@pytest.mark.parametrize("args,code,message", [
    (["route", "Tiruchirappalli", "Madurai"], 0,
     "Tiruchirappalli -> Dindigul -> Madurai (165 km)"),
    (["route", "Tiruchirappalli", "Rameswaram"], 0,
     "No route from Tiruchirappalli to Rameswaram"),
    (["route", "Trichy", "Madurai"], 1, "Error: Unknown town: Trichy"),
    (["summary", "missing.csv"], 1, "Error: file not found: missing.csv"),
])
def test_cli_messages(args, code, message, capsys):
    assert vps.main(args) == code
    out, err = capsys.readouterr()
    assert (out, err) == (("", message + "\n") if code else (message + "\n", ""))


def test_custom_roads(tmp_path, capsys):
    roads = tmp_path / "roads.csv"
    roads.write_text("from,to,km\nA,B,3\nB,C,4\nA,C,9\n", encoding="utf-8")
    assert vps.main(["route", "C", "A", "--roads", str(roads)]) == 0
    assert capsys.readouterr().out == "C -> B -> A (7 km)\n"
