# Validation check function
# User galat input de sakta hai (string instead of number)

def get_float_input(msg):

    while True:
        try:
            return float(input(msg))
        except:
            print("❌ Please enter a valid number!")

def get_non_empty(msg):
    while True:
        value = input(msg).strip()
        if value:
            return value
        print("❌ Cannot be empty!")   

