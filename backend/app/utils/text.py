import re


def clean_text(text: str) -> str:

    # Remove excessive spaces

    text = re.sub(
        r"\s+",
        " ",
        text
    )


    # Remove common crawler noise

    unwanted = [
        "Notice: This page displays a fallback because interactive scripts did not run.",
        "Possible causes include disabled JavaScript or failure to load scripts or stylesheets."
    ]


    for item in unwanted:
        text = text.replace(
            item,
            ""
        )


    return text.strip()