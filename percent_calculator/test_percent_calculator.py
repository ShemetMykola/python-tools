
from percent_calculator import calculate_compound_interest

def test_compound_interest():
    assert calculate_compound_interest(100, 5, 1) == 105.0
    assert calculate_compound_interest(200, 10, 2) == 242.0

if __name__ == "__main__":
    test_compound_interest()
    print("All tests passed!")
