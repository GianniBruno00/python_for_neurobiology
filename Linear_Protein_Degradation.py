# Although redundant, this explicit condition helps me
# visualize the program's logic at this stage of learning.
# Sorry for the bad coding :)

import sys
proteins = {
    "APP": 100,
    "Tau": 150,
    "Amyloid Beta": 80,
    "Alpha Synuclein": 120,
    "TDP-43": 90,
    "GFAP": 200,
    "PSD-95": 60,
    "Synaptophysin": 75
}

#empty list to store samples

samples = []

value = {k.casefold(): v for k, v in proteins.items()}

def main():
    
# saving your sample ID

    sample_ID = input("Sample ID: ")
    if is_valid(sample_ID):
        print("Valid ID")

# retrieving protein from database
    
    p = input("Select protein from database: ").strip()
    mass = selected_protein(p)
    if mass is not None:
        my_sample = ProteinSample(sample_ID, p, mass, 5)
        samples.append(my_sample) 

    print("Degradation simulation of selected protein.")
    termination = deg(my_sample.mass)
    my_sample.mass = termination
    print(f"Final quantity before degration stops: {termination} ng")

    final = input("Do you want to save another sample? ")
    if final == "Yes" or final == "yes" or final == "y":
        main()
    else: 
        print("Saved samples: ", samples)
        final_retrieve = input("Do you want to retrieve a selected samples? ")
        if final_retrieve == "Yes" or final_retrieve  == "yes" or final_retrieve == "y":
            retrieve = input("Which one? ").strip()
            for item in samples:
                if retrieve == item.sample_spec:
                    print(item.show_info())
                    sys.exit()
        else:
            print("Closing program.")
            sys.exit()
        


def selected_protein(p_name):  
    quantity = value.get(p_name)
    while True:    
        if quantity is not None:
            print(f"Protein found. Initial quantity: {quantity} ng")
            return quantity
        else:
            print("Protein not found")
            break
        
def is_valid(id):
    min_num = sum(n.isdigit() for n in id)
    number_found = False
    while True:
        for n in id:
            if n.isdigit():
                if number_found == False and n == "0":
                    print("Invalid ID, please retry: ")
                    main()
                number_found = True
        if 3 <= len(id) <= 8 and id[:2].isalpha() and id[-1:].isdigit() and min_num >= 2 and id.isalnum():
            return True
        else: 
            print("Invalid ID, please retry: ")
            main()
            break

def deg(starting):
    constant = float(input("Insert your defined time constant: "))
    while starting > 0:
        if constant in [3, 5, 7, 9, 10, 15, 20]:
            starting -= constant
            if starting - constant < 0:
                
                print("Degradation exceeds protein quantity. Correct physiological value.")
                break
            elif starting - constant == 0:
                print("No further degradation. Minimum quantity obtained. Correct physiological value.")
                break
        elif constant not in [3, 5, 7, 9, 10, 15, 20]: 
            print("Not valid constant.")
            constant = float(input("Insert your defined time constant: "))
        
            
    return starting

class ProteinSample:
    def __init__(self, sample_spec, name, mass, volume):
        self.sample_spec = sample_spec
        self.name = name
        self.mass = mass
        self.volume = volume

    def concentration(self):
        return f"{self.mass / self.volume} ng/mL"

    def show_info(self):
        return (
            f"Sample ID: {(self.sample_spec).upper()}\n"
            f"Protein: {(self.name).upper()}\n"
            f"Mass: {self.mass} ng\n"
            f"Volume: {self.volume} mL\n"
            f"Concentration: {self.concentration()}"
        )
    def __repr__(self):
        ID = (self.sample_spec).upper(), (self.name).upper(), self.concentration()
        return f"\n{ID}\n"
        

main()
