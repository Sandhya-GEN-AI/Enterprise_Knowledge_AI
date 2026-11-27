
from pathlib import Path

import pymupdf


BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_FILE = (
    BASE_DIR / "data" / "raw" / "employee_handbook.pdf"
)


def create_sample_pdf():

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    pages = [
        (
            "Employee Benefits",
            "Employees receive medical insurance coverage.\n"
            "The company provides wellness programs.\n"
            "Employees may nominate eligible dependents."
        ),
        (
            "Professional Training",
            "Employees can claim up to INR 15000 per year\n"
            "for approved professional training.\n"
            "Training reimbursement requires manager approval."
        ),
        (
            "Travel Reimbursement",
            "Business travel expenses are reimbursed\n"
            "after submission of valid receipts.\n"
            "Travel claims must be submitted within 30 days."
        )
    ]

    with pymupdf.open() as document:

        for title, content in pages:

            page = document.new_page()

            page.insert_text(
                (50, 60),
                title,
                fontsize=18
            )

            page.insert_text(
                (50, 110),
                content,
                fontsize=12
            )

        document.save(str(OUTPUT_FILE))

    print(f"Sample PDF created: {OUTPUT_FILE}")


if __name__ == "__main__":
    create_sample_pdf()
