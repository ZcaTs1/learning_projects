from numGuess import binary_algorithm, cheat_detection

def test_binary_algo():
    assert binary_algorithm(1, 100) == 50
    assert binary_algorithm(99, 100) == 99

def test_cheat_detection():
    assert cheat_detection(51, 74) == False
    assert cheat_detection(75, 74) == True
    assert cheat_detection(99, 100) == False
    assert cheat_detection(100, 100) == False

