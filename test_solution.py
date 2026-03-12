from solution import count_four_legged_animals, count_four_legged_animals_optimized

def test_normal_case_1():
        assert count_four_legged_animals(['lion','monkey','deer']) == 2
        
def test_normal_case_2():
        assert count_four_legged_animals(['elephant','snake','centipede']) == 1

def test_normal_case_3():
        assert count_four_legged_animals(['cat','dog','horse','ant']) == 3

def test_edge_case_blank():
        assert count_four_legged_animals([]) == 0

def test_edge_case_non_four():
        assert count_four_legged_animals(['snake','centipede','parrot','ant']) == 0

def test_edge_case_duplicate():
        assert count_four_legged_animals(['horse','ostrich','horse','cat']) == 3


def test_normal_case_1_opt():
        assert count_four_legged_animals_optimized(['lion','monkey','deer']) == 2
        
def test_normal_case_2_opt():
        assert count_four_legged_animals_optimized(['elephant','snake','centipede']) == 1

def test_normal_case_3_opt():
        assert count_four_legged_animals_optimized(['cat','dog','horse','ant']) == 3

def test_edge_case_blank_opt():
        assert count_four_legged_animals_optimized([]) == 0

def test_edge_case_non_four_opt():
        assert count_four_legged_animals_optimized(['snake','centipede','parrot','ant']) == 0

def test_edge_case_duplicate_opt():
        assert count_four_legged_animals_optimized(['horse','ostrich','horse','cat']) == 3