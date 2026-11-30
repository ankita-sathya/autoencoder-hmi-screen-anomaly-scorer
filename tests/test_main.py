from src.main import calculate_reconstruction_error, detect_anomaly, score_anomaly, demo

def test_calculate_reconstruction_error():
    original = [1, 2, 3, 4, 5]
    reconstructed = [1, 2, 3, 4, 6]
    assert calculate_reconstruction_error(original, reconstructed) == 1

def test_detect_anomaly():
    error = 1
    threshold = 0.5
    assert detect_anomaly(error, threshold) == True

def test_score_anomaly():
    anomaly = True
    assert score_anomaly(anomaly) == 1

def test_demo():
    result = demo()
    assert result == {
        "anomaly": True,
        "error": 1,
        "original": [1, 2, 3, 4, 5],
        "reconstructed": [1, 2, 3, 4, 6],
        "score": 1
    }
