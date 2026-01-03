from stats import get_report
import sys

def main():
    if len(sys.argv) == 2:
        path = sys.argv[1]
        report = get_report(path)
        print(report)
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)    

main()