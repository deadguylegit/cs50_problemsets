def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # No periods, spaces, or punctuation marks are allowed
    if not s.isalnum():
        return False
    
    # “All vanity plates must start with at least two letters.”
    if not s[:2].isalpha():
        return False
    
    # vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.
    if not 2<=len(s)<=6:
        return False
    # The first number used cannot be a ‘0’.
    # Numbers cannot be used in the middle of a plate; they must come at the end.
    number=False
    
    for element in s:
        
        if element.isdigit():

            if number==False:
                if element=='0':
                    return False
            
            number=True
           
        if element.isalpha():
            if number==True:
                return False
            
    return True


if __name__=="__main__":
    main()