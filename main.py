# Entry: telung bahan endhog-butter-parmesan, trike geni paling cilik lan sabar ngaduk.
import os

ENTRY = (
    "Whisk 3 eggs with grated parmesan, cook in foaming butter on the "
    "lowest heat, stirring slowly until glossy ribbons form: silky, "
    "custardy, restaurant eggs."
)
LIMIT = 160


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
