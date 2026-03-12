from solution import count_four_legged_animals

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