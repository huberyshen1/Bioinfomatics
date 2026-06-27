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