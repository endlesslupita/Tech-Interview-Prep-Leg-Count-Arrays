# naive code

def count_four_legged_animals(animals):
    """
    Counts and outputs the total number of four-legged animals in the input array.

    Time complexity: O(n)
    Space complexity: O(1)
    """

    four_legged_animals = 0
    leg_count_list = ['lion', 'deer', 'elephant', 'horse', 'dog', 'cat']

    for animal in animals:
        if animal in leg_count_list:
            four_legged_animals += 1

    return four_legged_animals

# Input:  ['lion', 'monkey', 'deer', 'snake', 'elephant']
#          ^
#          |
#          Check against set: {lion, deer, elephant, horse, dog, cat}
#          'lion' --> HIT  --> count = 1

# Input:  ['lion', 'monkey', 'deer', 'snake', 'elephant']
#                   ^
#                   |
#                   'monkey' --> MISS --> count = 1

# Input:  ['lion', 'monkey', 'deer', 'snake', 'elephant']
#                             ^
#                             |
#                             'deer' --> HIT  --> count = 2

# Input:  ['lion', 'monkey', 'deer', 'snake', 'elephant']
#                                     ^
#                                     |
#                                     'snake' --> MISS --> count = 2

# Input:  ['lion', 'monkey', 'deer', 'snake', 'elephant']
#                                              ^
#                                              |
#                                              'elephant' --> HIT --> count = 3

Output: 3
# optimized solution

def count_four_legged_animals_optimized(animals):
    """
    Counts and outputs the total number of four-legged animals in the input array.

    Time complexity: O(n)
    Space complexity: O(1)
    """
    four_legged_animals = 0
    leg_count_set = {'lion', 'deer', 'elephant', 'horse', 'dog', 'cat'}

    for animal in animals:
        if animal in leg_count_set:
            four_legged_animals += 1

    return four_legged_animals



if __name__ == '__main__':
    animals = ['lion','monkey','deer','snake','elephant']
    print(count_four_legged_animals(animals))
    print(count_four_legged_animals_optimized(animals))