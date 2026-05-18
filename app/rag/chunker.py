def chunk_markdown_tables(markdown_text):

    lines = markdown_text.split("\n")

    chunks = []

    for line in lines:

        line = line.strip()

        # keep only table rows
        if line.startswith("|"):

            # ignore separator rows
            if "---" in line:
                continue

            chunks.append(line)

    return chunks