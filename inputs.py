def intput(message):
    """Takes an input and tries to turn it into an integer. If failed it repeat until success.
    """
    while True:
        num = input(message)
        try: 
            int(num)
        except:
            continue
        break
    return num

def valid_input(message,valid):
    """Takes a list of valid, stripped, lowercase strings and repeats the message until the user inputs one of them."""
    answer = None
    while answer not in valid:
        answer = input(message).strip().lower()
    return answer