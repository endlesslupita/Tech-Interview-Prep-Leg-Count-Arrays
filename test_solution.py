from solution import animal_leg_count_naive, animal_leg_count_opt

def test_normal_case_1():
        assert animal_leg_count_naive(['lion', 'monkey', 'deer', 'snake', 'elephant']) == 3

def test_normal_case_2():
        assert animal_leg_count_naive(['lion', 'worm', 'cat']) == 2

def test_normal_case_3():
        assert animal_leg_count_naive(['octopus','elephant']) == 1

def test_edge_case_1():
        assert animal_leg_count_naive([]) == 0

def test_edge_case_2():
        assert animal_leg_count_naive(['worm','parrot','ant','ostrich']) == 0

def test_edge_case_3():
        assert animal_leg_count_naive(['elephant', 'horse', 'dog', 'cat']) == 4

def test_normal_case_1_opt():
        assert animal_leg_count_opt(['lion', 'monkey', 'deer', 'snake', 'elephant']) == 3

def test_normal_case_2_opt():
        assert animal_leg_count_opt(['lion', 'worm', 'cat']) == 2

def test_normal_case_3_opt():
        assert animal_leg_count_opt(['octopus','elephant']) == 1

def test_edge_case_1_opt():
        assert animal_leg_count_opt([]) == 0

def test_edge_case_2_opt():
        assert animal_leg_count_opt(['worm','parrot','ant','ostrich']) == 0

def test_edge_case_3_opt():
        assert animal_leg_count_opt(['elephant', 'horse', 'dog', 'cat']) == 4

def test_edge_case_4_opt():
        assert animal_leg_count_opt(['horse', 'horse', 'dog', 'horse']) == 4