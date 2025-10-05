
def calculate_compound_interest(principal, rate, weeks):
    result = principal * ((1 + rate/100) ** weeks)
    return round(result, 2)

if __name__ == "__main__":
    print("After 10 weeks:", calculate_compound_interest(100, 5, 10))
