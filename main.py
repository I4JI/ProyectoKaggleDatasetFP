import json
from config import *
from loader import load_dataset
from procesador import process_dataset

def main():
    rows = load_dataset(DATASET_PATH)

    results = process_dataset(
        rows,
        NUM1_COL,
        NUM2_COL,
        TEXT_COL,
        L,
        PAD_CHAR
    )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

    print("Proceso terminado. Resultados guardados en", OUTPUT_FILE)

if __name__ == "__main__":
    main()
