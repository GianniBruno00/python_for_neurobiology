# Although redundant, this explicit condition helps me
# visualize the program's logic at this stage of learning.
# Sorry for the bad coding :)

def main():
    print("Degradation simulation of APP. Starting quantity: 100 ng")
    termination = deg()
    print(f"Final quantity before degradation stops: {termination} ng")

def deg():
    """
Simulates a simplified linear degradation of APP. Degradation parameters and biological assumptions are purely illustrative and intended for educational purposes.

"""
    starting = 100 
    constant = float(input("Insert your defined time constant: "))
    while starting > 0:
        if constant in [3, 5, 7, 9, 10, 15, 20]:
            if starting - constant < 0:
                print("Degradation exceeds protein quantity. Correct physiological value.")
                break
            elif constant in [3, 5, 7, 9, 10, 15, 20]:
                starting -= constant
                print(f"{starting} ng")
        elif constant not in [3, 5, 7, 9, 10, 15, 20]: 
            print("Not valid constant.")
            constant = float(input("Insert your defined time constant: "))
            
    return starting

main()
