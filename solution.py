# naive code

def count_four_legged_animals(animals):

    four_legged_animals = 0
    leg_count_list = ['lion', 'deer', 'elephant', 'horse', 'dog', 'cat']

    for animal in animals:
        if animal in leg_count_list:
            four_legged_animals += 1

    return four_legged_animals



if __name__ == '__main__':
    animals = ['lion','monkey','deer','snake','elephant']
    print(count_four_legged_animals(animals))
