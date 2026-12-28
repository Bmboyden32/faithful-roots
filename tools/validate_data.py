
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SCHEMAS = DATA / "schemas"

COLLECTIONS = {
    "people": "person",
    "relationships": "relationship",
    "genealogies": "genealogy",
    "sources": "source",
    "coverage": "coverage",
}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    errors = []
    total_records = 0

    print("Faithful Roots — Database Validation")
    print("=" * 45)

    for folder, schema_name in COLLECTIONS.items():
        schema_path = SCHEMAS / f"{schema_name}.schema.json"
        seen_ids = set()
        count = 0

        try:
            schema = load_json(schema_path)
            Draft202012Validator.check_schema(schema)

            validator = Draft202012Validator(
                schema,
                format_checker=FormatChecker()
            )

            print(f"PASS: {schema_name} schema")

        except Exception as error:
            errors.append(f"{schema_path.name}: {error}")
            continue

        for path in sorted((DATA / folder).rglob("*.json")):
            try:
                content = load_json(path)
                records = content if isinstance(content, list) else [content]

                for index, record in enumerate(records):
                    count += 1
                    location = f"{path.relative_to(ROOT)} [{index}]"

                    for error in validator.iter_errors(record):
                        errors.append(f"{location}: {error.message}")

                    if isinstance(record, dict):
                        record_id = record.get("id")

                        if isinstance(record_id, str):
                            if record_id in seen_ids:
                                errors.append(
                                    f"{location}: Duplicate ID {record_id}"
                                )
                            seen_ids.add(record_id)

            except Exception as error:
                errors.append(f"{path.name}: {error}")

        total_records += count
        print(f"{folder}: {count} records checked")

    print("=" * 45)
    print(f"Total records checked: {total_records}")
    print(f"Errors found: {len(errors)}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    if total_records == 0:
        print("NOTICE: No Biblical records imported yet.")

    print("Structural validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
