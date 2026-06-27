from helper import frequency_table

import requests

def main():
    print("Findings clumps")


    text = "AAAAAAACGCTAAAAAAAAA"
    k= 2
    window_length = 4 
    t = 2 

    clumps = find_clumps(text, k, window_length, t)
    print(clumps)

def find_clumps(text:str, k: int, window_length: int, t: int) -> list[str]:
    
    '''
    Finds all substrings of a given length in a llonger string that occur more than soem threshold number of times with in a short region
        
    Parameters:
    - text: str
    - k: int
    - window_length: int
    - t: int

    Output:
    - list [str]: all the strings of length k that occur at least t times with in a window of text of lengtth window length
    '''

    # what do we meed to check the errors:

    if k <= 0 or window_length <= 0 or t <= 0:
        raise ValueError("Error: non-Positive parameter given")
    
    if len(text) == 0:
        raise ValueError("Error: empty string")
    
    if k > window_length:
        raise ValueError("Error: k bigger than window length")

    if k > len(text):
        return []
    
    patterns: list[str] = []
    
    n = len(text)
    # we need to range all windows (having window_length of text )

    for i in range (n-window_length+1):
        # catalog number of counts of each k-mer in crrent window
        current_window = text[i:i+window_length]
        freq_map = frequency_table(current_window, k)
        # we could use a subroutine: patterns = add_new_frequent_strings(freq_map, patterns, t)

        # what occurs frequently
        for s, val in freq_map.items():
            # check to make sure the value is >= t and if I already added s into pattern
            if val >= t and (s not in patterns): # I found a clump 
                patterns.append(s)


    return patterns





if __name__ == '__main__':
    main()
