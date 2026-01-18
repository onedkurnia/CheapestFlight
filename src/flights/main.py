import json
import sys
from pathlib import Path
from typing import Dict, List

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.flights.solution import findCheapestPrice


def load_test_data(file_path: Path) -> Dict:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Test data file not found at {file_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in {file_path}: {e}")
        sys.exit(1)


def process_test_case(test_case: Dict, index: int) -> Dict:
    # Extract inputs
    n = test_case['n']
    flights = test_case['flights']
    src = test_case['src']
    dst = test_case['dst']
    k = test_case['k']
    
    # Execute algorithm
    result = findCheapestPrice(n, flights, src, dst, k)
    
    return {
        'index': index,
        'n': n,
        'flights': flights,
        'src': src,
        'dst': dst,
        'k': k,
        'result': result
    }


def display_results(results: List[Dict]) -> None:
    print("\n" + "=" * 70)
    print("CHEAPEST FLIGHT FINDER - RESULTS")
    print("=" * 70)
    
    # Display individual test results
    for res in results:
        print(f"\nTest Case {res['index']}:")
        print(f"    Cities:   {res['n']}")
        print(f"    From:     {res['src']} -> To: {res['dst']}")
        print(f"    Max Stops: {res['k']}")
        print(f"    Flights:  {res['flights']}")
        print(f"    Result:   {res['result']}")
    
    print("\n" + "=" * 70 + "\n")


def main():
    # Determine path to test data file
    current_dir = Path(__file__).parent
    project_root = current_dir.parent.parent
    data_file = project_root / "data" / "test_cases.json"
    
    # Load test data
    try:
        data = load_test_data(data_file)
        test_cases = data.get('test_cases', [])
        
        if not test_cases:
            print("Error: No test cases found in data file")
            sys.exit(1)
        
        print(f"\nLoaded {len(test_cases)} test cases from {data_file.name}")
        
    except Exception as e:
        print(f"Error loading test data: {e}")
        sys.exit(1)
    
    # Process all test cases
    results = []
    for i, test_case in enumerate(test_cases, 1):
        try:
            result = process_test_case(test_case, i)
            results.append(result)
        except Exception as e:
            print(f"Error processing test case #{i}: {e}")
            sys.exit(1)
    
    # Display results
    display_results(results)


if __name__ == "__main__":
    main()
