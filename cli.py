"""CLI without a web server:
    python cli.py ingest sample_data
    python cli.py ask "your question"
"""
import argparse, json
from app import service


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("ingest").add_argument("path")
    sub.add_parser("ask").add_argument("question")
    sub.add_parser("sources")
    args = ap.parse_args()
    p = service.build()
    if args.cmd == "ingest":
        print(json.dumps(p.ingest_dir(args.path), indent=2))
    elif args.cmd == "sources":
        print(json.dumps(p.index.sources(), indent=2))
    else:
        ask = getattr(service, "ask_clinical", None)
        a = ask(p, args.question) if ask else p.ask(args.question).dict()
        print(a["answer"], f"\n\nconfidence: {a['confidence']} ({a['confidence_label']})")
        for c in a["citations"][:4]:
            print(f"  [{c['tag']}] {c['source']} {c['meta'].get('section', '')}")


if __name__ == "__main__":
    main()
