def main():
    print('Dictionaries in Python')

    # polls = {}   # standard dictionary diclaration
    polls: dict[str, float] = {}  # type hinting dictionary declaration

    # lets add some elements
    polls["Pennsylvania"] = 0.517
    polls["Ohio"] = 0.488
    polls["Florida"] = 0.5
    polls["Texas"] = 0.378

    print("Number of elements in the dictionary is", len(polls))
    
    polls["Vermont"] = 0.69
    print( polls["Vermont"])

    # lets get rid of Florida
    if "Florida" in polls:
        del polls["Florida"]
    print(polls)

    # we can create a small list with prime numbers
    # primes = [2, 3, 5, 7, 11, 13]

    electroal_votes: dict[str, int] = {
        "Pennsylvania": 20,
        "Ohio": 18,
        "Texas": 38
    }

    update_vote_2024(electroal_votes)
    print("Updated electoral votes for 2024 election:", electroal_votes)

    # ranging over the dictionary
    for state in electroal_votes:
        print("number of votes for", state, "is", electroal_votes[state])

    # we can also get only the values of a dictionary with dict.values() method
    total_votes = 0

    for num_votes in electroal_votes.values():
        total_votes += num_votes

    print("total values:", total_votes)

def update_vote_2024(votes: dict[str, int]) -> None:
    
    '''
    update the electoral votes for 2024 election from 2020

    Parameters:
    - votes : dict[str, int] - a dictionary of state names and their electoral votes

    Returns:
    (None): updates the votes dictionary in place
    '''

    votes["Pennsylvania"] = 19
    votes["Ohio"] = 17
    votes["Texas"] = 40

def complement(dna: str) -> str:
    dna2 = ""
    # we can use a if/elif statement or a match statement
    comp_dict  = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }
    # now range over the string and complement each character
    for symbal in dna:
        dna2 += comp_dict[symbal]

    return dna2

if __name__ == '__main__':
    main()
