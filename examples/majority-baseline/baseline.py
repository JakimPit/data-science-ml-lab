import csv
from collections import Counter
from pathlib import Path


def score(train, test):
    if not train or not test:
        raise ValueError("Both splits need at least one observation")
    counts = Counter(train)
    prediction = min(counts, key=lambda label: (-counts[label], label))
    correct = sum(label == prediction for label in test)
    return prediction, correct, len(test)


if __name__ == "__main__":
    path = Path(__file__).with_name("observations.csv")
    samples = {"train": [], "test": []}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            samples[row["split"]].append(row["label"])
    prediction, correct, total = score(samples["train"], samples["test"])
    print(f"prediction={prediction} correct={correct}/{total} accuracy={correct / total:.2f}")
