def animal_leg_count_naive(animals):
    four_legged_count = 0
    four_legged_list = ['lion', 'deer', 'elephant', 'horse', 'dog', 'cat']

    for animal in animals:
        if animal in four_legged_list:
            four_legged_count += 1

    return four_legged_count

def animal_leg_count_opt(animals):
    four_legged_count_opt = 0
    four_legged_set = {'lion', 'deer', 'elephant', 'horse', 'dog', 'cat'}

    for animal in animals:
        if animal in four_legged_set:
            four_legged_count_opt += 1

    return four_legged_count_opt

if __name__ == '__main__':
    animals = ['lion', 'monkey', 'deer', 'snake', 'elephant']
    print(animal_leg_count_naive(animals))
    print(animal_leg_count_opt(animals))