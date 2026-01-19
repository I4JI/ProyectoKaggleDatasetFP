from validador import is_valid_row
from stats import computeStats
from textTransform import transformText

def process_dataset(rows, num1_col, num2_col, text_col, L, PAD_CHAR):

    total_rows = len(rows)

    # FILTER con lambda
    valid_rows = list(filter(
        lambda r: is_valid_row(r, num1_col, num2_col, text_col),
        rows
    ))

    discarded = total_rows - len(valid_rows)

    # MAP para extraer columnas
    nums1 = list(map(lambda r: float(r[num1_col]), valid_rows))
    nums2 = list(map(lambda r: float(r[num2_col]), valid_rows))

    texts_original = list(map(lambda r: r[text_col], valid_rows))

    # MAP para transformar textos
    texts_transformed = list(map(
        lambda t: transformText(t, L, PAD_CHAR),
        texts_original
    ))

    stats1 = computeStats(nums1)
    stats2 = computeStats(nums2)

    # Tomamos 3 ejemplos
    examples = list(zip(texts_original, texts_transformed))[:5]

    return {
        "total_rows": total_rows,
        "valid_rows": len(valid_rows),
        "discarded_rows": discarded,
        "stats_num1": stats1.__dict__,
        "stats_num2": stats2.__dict__,
        "L": L,
        "PAD_CHAR": PAD_CHAR,
        "examples": [
            {"original": o, "transformed": t}
            for o, t in examples
        ]
    }
