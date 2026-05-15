from fractions import Fraction

def decimal_to_fraction():
    print("--- Decimal to Fraction Converter ---")
    print("Type 'exit' to quit.")
    
    while True:
        user_input = input("\nEnter decimal (e.g., 2.8): ").strip().lower()
        
        if user_input == 'exit':
            print("Closing converter. Goodbye!")
            break
            
        try:
            # Convert input string to a float
            val = float(user_input)
            
            # Use limit_denominator to find the cleanest fraction
            # This handles cases like 0.3333333333 -> 1/3
            frac = Fraction(val).limit_denominator()
            
            print(f"Fractional Value: {frac.numerator}/{frac.denominator}")
            
        except ValueError:
            print("Invalid input! Please enter a number (e.g., 0.75) or 'exit'.")

if __name__ == "__main__":
    decimal_to_fraction()