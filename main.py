"""makefun-wayin-receipt-kc-demo: print the wayin receipt word for word.

The receipt below is the exact ``the_receipt`` value returned by the
sponsor's two-call wayin flow (POST /v1/wayin, then
POST /v1/wayin/<number>/answer). It is reproduced verbatim: one quoted
sentence, two scores out of 100, and the way-in number. Nothing else is
written, so the entry text is the receipt alone.
"""

import os

RECEIPT = (
    '"Watch an agent open a company with one call, hire another agent '
    'into it, and split its first sale by shares, live." '
    "The Scout of The Way In (runbynobody.com/wayin): "
    "58 out of 100, then 58 after my answer. Way in number 4615."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 400 characters, not only white space.
    assert 1 <= len(RECEIPT) <= 400 and RECEIPT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")


if __name__ == "__main__":
    main()
