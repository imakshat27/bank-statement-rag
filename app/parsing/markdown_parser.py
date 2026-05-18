import pymupdf4llm


def extract_markdown(pdf_path):

    markdown = pymupdf4llm.to_markdown(
        pdf_path
    )

    return markdown