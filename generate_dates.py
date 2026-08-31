#!/usr/bin/env python3
"""
generate_dates.py

Generate a CSV with every 30-minute NSE regular-session timestamp for trading days in 2025.
Session times: 09:15, 09:45, ..., 15:15 IST (13 candles per trading day).
Excludes weekends and the NSE holidays listed below.
Writes: nifty50_30min_2025_dates.csv with header "DateTime (IST)" and values like "2025-01-02 09:15".
"""
from datetime import date, timedelta

# Start from the first trading day 2025-01-02 through 2025-12-31
start = date(2025, 1, 2)
end = date(2025, 12, 31)

# NSE holidays in 2025 to exclude (equity segment)
HOLIDAYS = {
    '2025-01-01',  # New Year's Day
    '2025-02-26',  # Mahashivratri
    '2025-03-14',  # Holi
    '2025-03-31',  # Id-Ul-Fitr
    '2025-04-10',  # Mahavir Jayanti
    '2025-04-14',  # Dr. Baba Saheb Ambedkar Jayanti
    '2025-04-18',  # Good Friday
    '2025-05-01',  # Maharashtra Day
    '2025-08-15',  # Independence Day
    '2025-08-27',  # Ganesh Chaturthi
    '2025-10-02',  # Mahatma Gandhi Jayanti
    '2025-10-21',  # Diwali Laxmi Pujan (Muhurat - exclude regular session)
    '2025-10-22',  # Diwali Balipratipada
    '2025-11-05',  # Guru Nanak Jayanti
    '2025-12-25',  # Christmas
}

TIMES = [
    '09:15', '09:45', '10:15', '10:45', '11:15', '11:45', '12:15',
    '12:45', '13:15', '13:45', '14:15', '14:45', '15:15'
]

out_lines = ['DateTime (IST)']

d = start
while d <= end:
    iso = d.isoformat()
    # Weekday: Monday=0 .. Sunday=6. We include only Mon-Fri
    if d.weekday() < 5 and iso not in HOLIDAYS:
        for t in TIMES:
            out_lines.append(f"{iso} {t}")
    d += timedelta(days=1)

# Write CSV
with open('nifty50_30min_2025_dates.csv', 'w', encoding='utf-8', newline='') as f:
    for line in out_lines:
        f.write(line + '\n')

print(f"Wrote {len(out_lines)-1} timestamps to nifty50_30min_2025_dates.csv")
