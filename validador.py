def is_valid_row(row, num1_col, num2_col, text_col):
    try:
        float(row[num1_col])
        float(row[num2_col])
    except:
        return False

    text = row[text_col]
    if text is None or text.strip() == "":
        return False

    return True
