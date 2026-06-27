def main():
    print("Find frequent words in a string.")

    text = "ACGTTTTGAGACGTTTACGC"
    k = 3
    print(frequency_table(text,k))

    print("frequent words:", frequent_words(text, k))

def frequent_words(text:str, k:int) -> list[str]:
    '''
    Produces all most frequent "k-mers" in a string.

    Parameters:
    - text: str

    returns: 
    
    list[str]: list of the strings representing the most frequent k-mers in text
    '''
    if k == 0:
        raise ValueError("k must be greater than 0")    

    if k > len(text):
        return []

    freq_patterns = []

    # generate the frequent table
    freq_map = frequency_table(text, k)

    # what is the max value in the table?
    max_val = max_map_value(freq_map)

    # range over frequency table, and identify the strings (keys) that achieve the max value . When we find one, append it to freq_patterns
    
    for pattern, val in freq_map.items():
        if val == max_val:
            freq_patterns.append(pattern)
    
    return freq_patterns

def frequency_table(text: str, k:int) -> dict[str, int]:
    
    '''
    generate a frequenct table mapping k-mer substrings of a text to their number of occurances
    
    Parameters:
    - text: str
    - k: int

    returns: 
    
    dict[str, int]: keys are substrings of text having length k, vbalues are numbers of ocuurance of that substring

    '''

    if k == 0:
        raise ValueError("k must be greater than 0")    

    if k > len(text):
        return []

    freq_map: dict[str,float] = {}

    # slide a window along the text
    # range(over all the substrings of text of length k)
    n = len(text)

    # how many k-mers substrings are there
    # answer: n- k +1
    for i in range(n-k+1):
        pattern = text[i:i+k]
            
       # if pattern in freq_map:
       #      freq_map[pattern] += 1
            
       # else:
       #    freq_map[pattern] = 1

        freq_map[pattern] = freq_map.get(pattern, 0) + 1

    return freq_map



def max_map_value(map:dict[str, int]) -> int:
    
    
    # we can use return max(map.value()) 
    
    '''
    max_val = 0

    for val in map.values():
        if val > max_val:
            max_val = val

    return max_val
    '''

    vals = list(map.values())
    m = vals[0]

    for val in vals:
        if val > m:
            m = val
   
    return m









if __name__ == '__main__':
    main()