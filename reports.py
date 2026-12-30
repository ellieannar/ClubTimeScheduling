from pathlib import Path

from openpyxl.utils import get_column_letter
from openpyxl.workbook import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.worksheet.pagebreak import Break

from settings import settings

# TODO: Determine lasertag and gokart colors


def get_sorted_cabins(clubs):
    all_cabins = []

    # Gather cabins from every club time
    for cabins in clubs.values():
        for cabin in cabins:
            if cabin:
                # Sort campers within each cabin by last name
                sorted_cabin = sorted(
                    cabin,
                    key=lambda camper: camper.last.lower()
                )
                all_cabins.append(sorted_cabin)

    # Sort all cabins alphabetically by cabin name
    all_cabins.sort(key=lambda cabin: cabin[0].cabin.lower())

    return all_cabins


def generate_store_gokart_file(self):
    wb = Workbook()
    ws = wb.active

    ws.title = "Go Kart Clubs"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    ws.append(["Go Kart Clubs"])


    # Merge the first three cells in this row
    ws.merge_cells(
        start_row=ws.max_row,
        start_column=1,
        end_row=ws.max_row,
        end_column=2
    )
    # Bold and center the most recently added row
    for cell in ws[ws.max_row]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")

    ws.append(["Camper", "Cabin"])

    # Bold and center the most recently added row
    for cell in ws[ws.max_row]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")



    for cabin in get_sorted_cabins(settings.gokart_clubs):
        # Remember where this club time starts
        first_row = ws.max_row + 1

        for camper in cabin:
            ws.append([
                f"{camper.first} {camper.last}",
                f"{camper.cabin}"])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=2
            ):
                for cell in row:
                    cell.border = thin_border

        start_row = 3

        while start_row <= ws.max_row:
            cabin_name = ws.cell(start_row, 2).value

            end_row = start_row

            while (
                    end_row + 1 <= ws.max_row
                    and ws.cell(end_row + 1, 2).value == cabin_name
            ):
                end_row += 1

            if end_row > start_row:
                ws.merge_cells(
                    start_row=start_row,
                    start_column=2,
                    end_row=end_row,
                    end_column=2
                )

            ws.cell(start_row, 2).alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

            start_row = end_row + 1

            # Top and bottom borders
            for col in range(1, 3):
                ws.cell(first_row, col).border = Border(
                    top=thick,
                    left=ws.cell(first_row, col).border.left,
                    right=ws.cell(first_row, col).border.right,
                    bottom=ws.cell(first_row, col).border.bottom
                )

                ws.cell(last_row, col).border = Border(
                    bottom=thick,
                    left=ws.cell(last_row, col).border.left,
                    right=ws.cell(last_row, col).border.right,
                    top=ws.cell(last_row, col).border.top
                )

            # Left and right borders
            for row in range(first_row, last_row + 1):
                ws.cell(row, 1).border = Border(
                    left=thick,
                    top=ws.cell(row, 1).border.top,
                    bottom=ws.cell(row, 1).border.bottom
                )

                ws.cell(row, 2).border = Border(
                    right=thick,
                    top=ws.cell(row, 2).border.top,
                    bottom=ws.cell(row, 2).border.bottom
                )

        # Set width to max data width
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)

            for cell in column:
                # Skip merged cells
                if cell.__class__.__name__ == "MergedCell":
                    continue

                # Skip cells that are part of a merged range
                if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                    continue

                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))

            ws.column_dimensions[column_letter].width = max_length

    filename = Path("GoKartStore.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)


def generate_store_lasertag_file(self):
    wb = Workbook()
    ws = wb.active

    ws.title = "Laser Tag Clubs"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    ws.append(["Laser Tag Clubs"])


    # Merge the first three cells in this row
    ws.merge_cells(
        start_row=ws.max_row,
        start_column=1,
        end_row=ws.max_row,
        end_column=2
    )
    # Bold and center the most recently added row
    for cell in ws[ws.max_row]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")

    ws.append(["Camper", "Cabin"])

    # Bold and center the most recently added row
    for cell in ws[ws.max_row]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")



    for cabin in get_sorted_cabins(settings.lasertag_clubs):
        # Remember where this club time starts
        first_row = ws.max_row + 1

        for camper in cabin:
            ws.append([
                f"{camper.first} {camper.last}",
                f"{camper.cabin}"])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=2
            ):
                for cell in row:
                    cell.border = thin_border

        start_row = 3

        while start_row <= ws.max_row:
            cabin_name = ws.cell(start_row, 2).value

            end_row = start_row

            while (
                    end_row + 1 <= ws.max_row
                    and ws.cell(end_row + 1, 2).value == cabin_name
            ):
                end_row += 1

            if end_row > start_row:
                ws.merge_cells(
                    start_row=start_row,
                    start_column=2,
                    end_row=end_row,
                    end_column=2
                )

            ws.cell(start_row, 2).alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

            start_row = end_row + 1

            # Top and bottom borders
            for col in range(1, 3):
                ws.cell(first_row, col).border = Border(
                    top=thick,
                    left=ws.cell(first_row, col).border.left,
                    right=ws.cell(first_row, col).border.right,
                    bottom=ws.cell(first_row, col).border.bottom
                )

                ws.cell(last_row, col).border = Border(
                    bottom=thick,
                    left=ws.cell(last_row, col).border.left,
                    right=ws.cell(last_row, col).border.right,
                    top=ws.cell(last_row, col).border.top
                )

            # Left and right borders
            for row in range(first_row, last_row + 1):
                ws.cell(row, 1).border = Border(
                    left=thick,
                    top=ws.cell(row, 1).border.top,
                    bottom=ws.cell(row, 1).border.bottom
                )

                ws.cell(row, 2).border = Border(
                    right=thick,
                    top=ws.cell(row, 2).border.top,
                    bottom=ws.cell(row, 2).border.bottom
                )

        # Set width to max data width
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)

            for cell in column:
                # Skip merged cells
                if cell.__class__.__name__ == "MergedCell":
                    continue

                # Skip cells that are part of a merged range
                if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                    continue

                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))

            ws.column_dimensions[column_letter].width = max_length

    filename = Path("LaserTagStore.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)


def generate_counselor_gokart_file(self):
    wb = Workbook()
    ws = wb.active
    ws.title = "Go Kart Clubs"

    ws.oddHeader.center.text = "&BGO-KART CLUB SCHEDULE"
    ws.oddHeader.center.size = 18
    ws.oddHeader.center.font = "Arial"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for clubtime, cabins in settings.sorted_gokart_clubs.items():



        for cabin in cabins:
            ws.append(["Camper", "Cabin", "Club"])

            # Bold and center the most recently added row
            for cell in ws[ws.max_row]:
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal="center")

            # Remember where this club time starts
            first_row = ws.max_row

            for camper in cabin:
                # Append actual camper
                ws.append([
                        f"{camper.first} {camper.last}",
                        camper.cabin,
                        f"{settings.club_times[clubtime] }"
                    ])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=3
            ):
                for cell in row:
                    cell.border = thin_border

            ws.row_breaks.append(Break(id=ws.max_row))

            # Top and bottom borders
            for col in range(1, 4):
                ws.cell(first_row, col).border = Border(
                    top=thick,
                    left=ws.cell(first_row, col).border.left,
                    right=ws.cell(first_row, col).border.right,
                    bottom=ws.cell(first_row, col).border.bottom
                )

                ws.cell(last_row, col).border = Border(
                    bottom=thick,
                    left=ws.cell(last_row, col).border.left,
                    right=ws.cell(last_row, col).border.right,
                    top=ws.cell(last_row, col).border.top
                )

            # Left and right borders
            for row in range(first_row, last_row + 1):
                ws.cell(row, 1).border = Border(
                    left=thick,
                    top=ws.cell(row, 1).border.top,
                    bottom=ws.cell(row, 1).border.bottom
                )

                ws.cell(row, 3).border = Border(
                    right=thick,
                    top=ws.cell(row, 3).border.top,
                    bottom=ws.cell(row, 3).border.bottom
                )


    # Set width to max data width
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            # Skip merged cells
            if cell.__class__.__name__ == "MergedCell":
                continue

            # Skip cells that are part of a merged range
            if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                continue

            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length
    print("Did it")

    filename = Path("GoKartCounselors.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)


def generate_counselor_lasertag_file(self):
    wb = Workbook()
    ws = wb.active
    ws.title = "Laser Tag Clubs"

    ws.oddHeader.center.text = "&BLASER TAG CLUB SCHEDULE"
    ws.oddHeader.center.size = 18
    ws.oddHeader.center.font = "Arial"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for clubtime, cabins in settings.sorted_lasertag_clubs.items():



        for cabin in cabins:
            ws.append(["Camper", "Cabin", "Club"])

            # Bold and center the most recently added row
            for cell in ws[ws.max_row]:
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal="center")

            # Remember where this club time starts
            first_row = ws.max_row

            for camper in cabin:
                # Append actual camper
                ws.append([
                        f"{camper.first} {camper.last}",
                        camper.cabin,
                        f"{settings.club_times[clubtime] }"
                    ])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=3
            ):
                for cell in row:
                    cell.border = thin_border

            ws.row_breaks.append(Break(id=ws.max_row))

            # Top and bottom borders
            for col in range(1, 4):
                ws.cell(first_row, col).border = Border(
                    top=thick,
                    left=ws.cell(first_row, col).border.left,
                    right=ws.cell(first_row, col).border.right,
                    bottom=ws.cell(first_row, col).border.bottom
                )

                ws.cell(last_row, col).border = Border(
                    bottom=thick,
                    left=ws.cell(last_row, col).border.left,
                    right=ws.cell(last_row, col).border.right,
                    top=ws.cell(last_row, col).border.top
                )

            # Left and right borders
            for row in range(first_row, last_row + 1):
                ws.cell(row, 1).border = Border(
                    left=thick,
                    top=ws.cell(row, 1).border.top,
                    bottom=ws.cell(row, 1).border.bottom
                )

                ws.cell(row, 3).border = Border(
                    right=thick,
                    top=ws.cell(row, 3).border.top,
                    bottom=ws.cell(row, 3).border.bottom
                )


    # Set width to max data width
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            # Skip merged cells
            if cell.__class__.__name__ == "MergedCell":
                continue

            # Skip cells that are part of a merged range
            if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                continue

            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length
    print("Did it")

    filename = Path("LaserTagCounselors.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)


def generate_leadership_gokart_file(self):
    wb = Workbook()
    ws = wb.active

    ws.title = "Go Kart Clubs"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for clubtime, cabins in settings.sorted_gokart_clubs.items():

        ws.append([f"{settings.club_times[clubtime]}"])

        # Remember where this club time starts
        first_row = ws.max_row

        # Merge the first three cells in this row
        ws.merge_cells(
            start_row=ws.max_row,
            start_column=1,
            end_row=ws.max_row,
            end_column=3
        )

        for cell in ws[ws.max_row]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")

        ws.append(["Camper", "Cabin", "Club"])

        # Bold and center the most recently added row
        for cell in ws[ws.max_row]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")



        for cabin in cabins:
            for camper in cabin:
                ws.append([
                    f"{camper.first} {camper.last}",
                    camper.cabin,
                    f"{settings.club_times[clubtime] }"
                ])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=3
            ):
                for cell in row:
                    cell.border = thin_border

        # Top and bottom borders
        for col in range(1, 4):
            ws.cell(first_row, col).border = Border(
                top=thick,
                left=ws.cell(first_row, col).border.left,
                right=ws.cell(first_row, col).border.right,
                bottom=ws.cell(first_row, col).border.bottom
            )

            ws.cell(last_row, col).border = Border(
                bottom=thick,
                left=ws.cell(last_row, col).border.left,
                right=ws.cell(last_row, col).border.right,
                top=ws.cell(last_row, col).border.top
            )

        # Left and right borders
        for row in range(first_row, last_row + 1):
            ws.cell(row, 1).border = Border(
                left=thick,
                top=ws.cell(row, 1).border.top,
                bottom=ws.cell(row, 1).border.bottom
            )

            ws.cell(row, 3).border = Border(
                right=thick,
                top=ws.cell(row, 3).border.top,
                bottom=ws.cell(row, 3).border.bottom
            )

        ws.append([])


    # Set width to max data width
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            # Skip merged cells
            if cell.__class__.__name__ == "MergedCell":
                continue

            # Skip cells that are part of a merged range
            if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                continue

            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length

    filename = Path("GoKartLeadership.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)


def generate_leadership_lasertag_file(self):
    wb = Workbook()
    ws = wb.active

    ws.title = "Laser Tag Clubs"

    thick = Side(style="thick")

    outside_border = Border(
        top=thick,
        bottom=thick,
        left=thick,
        right=thick
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for clubtime, cabins in settings.sorted_lasertag_clubs.items():

        ws.append([f"{settings.club_times[clubtime]}"])

        # Remember where this club time starts
        first_row = ws.max_row

        # Merge the first three cells in this row
        ws.merge_cells(
            start_row=ws.max_row,
            start_column=1,
            end_row=ws.max_row,
            end_column=3
        )

        for cell in ws[ws.max_row]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")

        ws.append(["Camper", "Cabin", "Club"])

        # Bold and center the most recently added row
        for cell in ws[ws.max_row]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")



        for cabin in cabins:
            for camper in cabin:
                ws.append([
                    f"{camper.first} {camper.last}",
                    camper.cabin,
                    f"{settings.club_times[clubtime] }"
                ])

            # Remember where this club time ends
            last_row = ws.max_row

            # Apply borders to all cells in this club time's section
            for row in ws.iter_rows(
                    min_row=first_row,
                    max_row=last_row,
                    min_col=1,
                    max_col=3
            ):
                for cell in row:
                    cell.border = thin_border

        # Top and bottom borders
        for col in range(1, 4):
            ws.cell(first_row, col).border = Border(
                top=thick,
                left=ws.cell(first_row, col).border.left,
                right=ws.cell(first_row, col).border.right,
                bottom=ws.cell(first_row, col).border.bottom
            )

            ws.cell(last_row, col).border = Border(
                bottom=thick,
                left=ws.cell(last_row, col).border.left,
                right=ws.cell(last_row, col).border.right,
                top=ws.cell(last_row, col).border.top
            )

        # Left and right borders
        for row in range(first_row, last_row + 1):
            ws.cell(row, 1).border = Border(
                left=thick,
                top=ws.cell(row, 1).border.top,
                bottom=ws.cell(row, 1).border.bottom
            )

            ws.cell(row, 3).border = Border(
                right=thick,
                top=ws.cell(row, 3).border.top,
                bottom=ws.cell(row, 3).border.bottom
            )

        ws.append([])


    # Set width to max data width
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            # Skip merged cells
            if cell.__class__.__name__ == "MergedCell":
                continue

            # Skip cells that are part of a merged range
            if any(cell.coordinate in merged_range for merged_range in ws.merged_cells.ranges):
                continue

            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length

    filename = Path("LaserTagLeadership.xlsx")
    wb.save(filename)
    self.generated_reports.append(filename)