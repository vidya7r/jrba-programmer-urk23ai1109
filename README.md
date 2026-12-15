# Vaigai Parcel Service

Check courier bookings, export a JSON report and find the shortest route between towns.

## Setup

Use Python 3.10 or newer. Run commands from the project root. The application uses the standard library. Install pytest for the tests.

```powershell
python -m pip install -r requirements.txt
python -m pytest -v
```

## Commands

| Command | Purpose | Exit codes |
| --- | --- | --- |
| `python vps.py summary data/bookings.csv` | Show valid and rejected counts, total charges and service counts. | 0 success including rejected rows, 1 file error, 2 argument error |
| `python vps.py export data/bookings.csv out/report.json` | Create the output folder and write valid parcels, charges and rejected line numbers with reasons. | 0 success, 1 file error, 2 argument error |
| `python vps.py route Tiruchirappalli Madurai` | Print the shortest path and distance. Add `--roads data/roads.csv` to choose a road file. | 0 route found or disconnected towns, 1 unknown town or file/data error, 2 argument error |

The sample CSV includes intentional mistakes. Expect 11 valid bookings, 7 rejections and Rs 2085 in charges. Blank lines count toward physical line numbers.

## Additional demo checks

After export, open `out/report.json` in your editor. Try these commands in PowerShell.

```powershell
python vps.py route Tiruchirappalli Rameswaram
python vps.py summary missing.csv
Write-Output $LASTEXITCODE
python -m pytest
```

Run `python bench.py` to compare list, binary search and set lookups.
