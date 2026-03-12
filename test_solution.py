from solution import count_four_legged_animals

def test_normal_case_1():
        assert count_four_legged_animals(['lion','monkey','deer']) == 2
        
def test_normal_case_2():
        assert count_four_legged_animals(['elephant','snake','centipede']) == 1

def test_normal_case_3():
        assert count_four_legged_animals(['cat','dog','horse','ant']) == 3