from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")  # save plots to a file, no pop-up window
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "ml" / "data" / "raw" / "UCI HAR Dataset"

ACTIVITIES = {
    1: "WALKING", 2: "WALKING_UPSTAIRS", 3: "WALKING_DOWNSTAIRS",
    4: "SITTING", 5: "STANDING", 6: "LAYING",
}

# accelerometer (includes gravity, unit g) and gyroscope (rad/s), 3 axes each
SIGNALS = ["total_acc_x", "total_acc_y", "total_acc_z",
           "body_gyro_x", "body_gyro_y", "body_gyro_z"]


def load_split(split):
    """Return X with shape (windows, 128 readings, 6 signals) and labels y."""
    arrays = []
    for name in SIGNALS:
        path = BASE / split / "Inertial Signals" / f"{name}_{split}.txt"
        arrays.append(np.loadtxt(path))          # (windows, 128)
    X = np.stack(arrays, axis=2)                 # (windows, 128, 6)
    y = np.loadtxt(BASE / split / f"y_{split}.txt", dtype=int)
    return X, y


if __name__ == "__main__":
    X_train, y_train = load_split("train")
    X_test, y_test = load_split("test")

    print("Train windows:", X_train.shape, " Test windows:", X_test.shape)
    print("Missing values (NaN):", int(np.isnan(X_train).sum() + np.isnan(X_test).sum()))

    print("\nWindows per activity (train):")
    for code, name in ACTIVITIES.items():
        print(f"  {name:20s} {int((y_train == code).sum())}")

    # signal magnitude of acceleration = sqrt(x^2 + y^2 + z^2)
    mag = np.sqrt((X_train[:, :, :3] ** 2).sum(axis=2))   # (windows, 128)
    print("\nAverage acceleration variation (std) per activity:")
    for code, name in ACTIVITIES.items():
        print(f"  {name:20s} {mag[y_train == code].std(axis=1).mean():.4f}")

    # one example window per activity
    fig, axes = plt.subplots(3, 2, figsize=(10, 8), sharey=True)
    for ax, (code, name) in zip(axes.ravel(), ACTIVITIES.items()):
        idx = np.where(y_train == code)[0][0]
        ax.plot(mag[idx])
        ax.set_title(name)
    fig.suptitle("Acceleration magnitude, one 2.56 s window per activity")
    fig.tight_layout()
    out = ROOT / "ml" / "data" / "har_windows.png"
    fig.savefig(out)
    print("\nSaved plot to", out)