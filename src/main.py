import json

def calculate_reconstruction_error(original, reconstructed):
    """Calculate the reconstruction error between original and reconstructed data."""
    return sum((a - b) ** 2 for a, b in zip(original, reconstructed))

def detect_anomaly(error, threshold):
    """Detect anomaly based on reconstruction error and threshold."""
    return error > threshold

def score_anomaly(anomaly):
    """Score the anomaly based on its presence."""
    return 1 if anomaly else 0

def demo() -> dict:
    """Run the anomaly detection on small sample data."""
    original = [1, 2, 3, 4, 5]
    reconstructed = [1, 2, 3, 4, 6]
    threshold = 0.5
    error = calculate_reconstruction_error(original, reconstructed)
    anomaly = detect_anomaly(error, threshold)
    score = score_anomaly(anomaly)
    return {
        "original": original,
        "reconstructed": reconstructed,
        "error": error,
        "anomaly": anomaly,
        "score": score
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
