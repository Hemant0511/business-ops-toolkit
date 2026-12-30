import argparse
import json
from datetime import date
from pathlib import Path
from marketing import Campaign
from insurance import calculate
from crm import prioritize
from distributor import Distributor

def main():
    parser = argparse.ArgumentParser(description="Small-business operations demos")
    parser.add_argument("project", choices=["marketing", "insurance", "crm", "distributor"])
    parser.add_argument("--input", type=Path, required=True, help="JSON input file")
    parser.add_argument("--today", type=date.fromisoformat, help="CRM reference date (YYYY-MM-DD)")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        if args.project == "marketing":
            result = Campaign(**data).plan()
        elif args.project == "insurance":
            result = calculate(data)
        elif args.project == "crm":
            result = prioritize(data, args.today)
        else:
            engine = Distributor(data["stock"])
            for order in data["orders"]:
                engine.place(**order)
            for event in data.get("transitions", []):
                engine.transition(**event)
            result = {"stock": engine.stock, "orders": engine.orders}
        print(json.dumps(result, indent=2))
    except (ValueError, KeyError, TypeError, OSError, ArithmeticError) as exc:
        parser.exit(2, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
