from pathlib import Path
from datetime import datetime
import tempfile

from playwright.sync_api import sync_playwright


class PDFService:

    TEMPLATE = (
        Path(__file__).parent.parent
        / "templates"
        / "vocabulary.html"
    )

    # =====================================
    # Create HTML
    # =====================================

    @staticmethod
    def create_html(
        rows,
        title,
        total,
        range_text="All Words"
    ):

        with open(
            PDFService.TEMPLATE,
            "r",
            encoding="utf-8"
        ) as file:

            html = file.read()

        # ---------------------------------
        # Logo
        # ---------------------------------

        logo_path = (
            Path(__file__).parent.parent
            / "assets"
            / "germany.png"
        ).resolve().as_uri()

        html = html.replace(
            "{{ LOGO }}",
            logo_path
        )

        # ---------------------------------
        # Variables
        # ---------------------------------

        html = html.replace(
            "{{ TITLE }}",
            title
        )

        html = html.replace(
            "{{ RANGE }}",
            range_text
        )

        html = html.replace(
            "{{ TOTAL }}",
            str(total)
        )

        html = html.replace(
            "{{ DATE }}",
            datetime.now().strftime(
                "%d %B %Y"
            )
        )

        # ---------------------------------
        # Table Rows
        # ---------------------------------

        table = ""

        for row in rows:

            table += f"""
<tr>

<td>{row[0]}</td>

<td>{row[1]}</td>

<td>{row[2]}</td>

<td>{row[3]}</td>

<td>{row[4]}</td>

<td>{str(row[5]).split(" ")[0]}</td>

</tr>
"""

        html = html.replace(
            "{{ TABLE_ROWS }}",
            table
        )

        return html

    # =====================================
    # Save PDF
    # =====================================

    @staticmethod
    def save_pdf(
        html,
        filename
    ):

        temp = tempfile.NamedTemporaryFile(

            delete=False,

            suffix=".html",

            mode="w",

            encoding="utf-8"

        )

        temp.write(html)

        temp.close()

        html_file = Path(temp.name)

        try:

            with sync_playwright() as p:

                browser = p.chromium.launch(
                    headless=True
                )

                page = browser.new_page()

                page.goto(
                    html_file.as_uri(),
                    wait_until="networkidle"
                )
                page.pdf(

                    path=str(filename),

                    format="A4",

                    landscape=True,

                    print_background=True,

                    margin={

                        "top": "8mm",

                        "bottom": "8mm",

                        "left": "8mm",

                        "right": "8mm"

                    }

                )

                browser.close()

        finally:

            try:

                html_file.unlink()

            except Exception:

                pass

    # =====================================
    # Export All
    # =====================================

    @staticmethod
    def export_all(rows, filename):

        html = PDFService.create_html(

            rows=rows,

            title="German Vocabulary Manager",

            total=len(rows),

            range_text="All Words"

        )

        PDFService.save_pdf(

            html,

            filename

        )

    # =====================================
    # Export Range
    # =====================================

    @staticmethod
    def export_range(
        rows,
        start,
        end,
        filename
    ):

        selected = []

        for row in rows:

            try:
                serial = int(row[0])
            except Exception:
                continue

            if start <= serial <= end:
                selected.append(row)

        if not selected:
            raise Exception(
                "No words found in selected range."
            )

        html = PDFService.create_html(

            rows=selected,

            title="German Vocabulary Manager",

            total=len(selected),

            range_text=f"{start} - {end}"

        )

        PDFService.save_pdf(

            html,

            filename

        )