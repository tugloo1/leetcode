


def nth_license_plate(n):
    prefix = ''
    suffix_length = 5

    while n > 0:
        end_range = 10 ** suffix_length - 1 # Realized I made a mistake here, It should len(prefix) * 10 ** suffix_length - 1  but I will keep what I had originally
        # I winded up basically checking if the n exists in the suffix region only
        if n > end_range:
            n -= end_range
        else:
            # Case1 The letters are all Z or it starts with '':
            new_prefix = ''
            for i in range(len(prefix) + 1):
                new_prefix += 'A'
            # Case2 : # The letters are not all Z so you increment(go from AA -> AB or AZ to BA for example)

        # I did something here where i did return return prefix + pad(n)


    return None
