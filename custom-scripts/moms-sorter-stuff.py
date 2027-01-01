import re
from pathlib import Path

content = Path("mom.txt").read_text(encoding="utf-8")

contacts = []

for line in content.splitlines():
    line = line.replace("\u2060", "").strip()

    if not line:
        continue

    # Extract entry number
    number, remaining = line.split(".", 1)

    # Extract phone number
    match = re.search(r"0[0-9-]{8,}", remaining)

    if match:
        name = remaining[:match.start()].strip(" .-")
        phone = match.group().replace("-", "")
        notes = remaining[match.end():].strip(" .()")
    else:
        # Separate name from additional notes
        parts = re.split(
            r"\.?\s*\(?titip\s+",
            remaining,
            maxsplit=1,
            flags=re.IGNORECASE
        )

        name = parts[0].strip(" .")
        phone = None
        notes = f"Titip {parts[1].strip(' )')}" if len(parts) > 1 else ""

    contacts.append({
        "number": int(number),
        "name": name,
        "phone": phone,
        "notes": notes
    })

from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

contacts.sort(key=lambda contact: contact["name"].casefold())

wb = Workbook()
ws = wb.active
ws.title = "Contacts"

# Column headers
ws.append(["No.", "Name", "Phone Number", "Notes"])

# Populate rows
for i, contact in enumerate(contacts, start=1):
    ws.append([
        i,
        contact["name"],
        contact["phone"] or "",
        contact["notes"]
    ])

# Format phone numbers as text
for cell in ws["C"][1:]:
    cell.number_format = "@"

# Create formatted Excel table
table = Table(
    displayName="ContactsTable",
    ref=f"A1:D{ws.max_row}"
)

table.tableStyleInfo = TableStyleInfo(
    name="TableStyleMedium2",
    showRowStripes=True
)

ws.add_table(table)

# Adjust column widths
ws.column_dimensions["A"].width = 8
ws.column_dimensions["B"].width = 25
ws.column_dimensions["C"].width = 22
ws.column_dimensions["D"].width = 30

# Freeze header row
ws.freeze_panes = "A2"

wb.save("contacts.xlsx")