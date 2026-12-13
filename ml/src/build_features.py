from pathlib import Path

import numpy as np

from explore_har import load_split, SIGNALS, ACTIVITIES

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "ml" / "data" / "processed"

SIGNAL_NAMES = SIGNALS + ["acc_mag", "gyro_mag"]
STATS = ["mean", "std", "min", "max", "energy"]
FEATURE_NAMES = [f"{sig}_{stat}" for stat in STATS for sig in SIGNAL_NAMES]


def window_features(X):
    """X has shape (windows, 128, 6). Returns (windows, 40)."""
    acc_mag = np.sqrt((X[:, :, :3] ** 2).sum(axis=2))    # rotation-independent
    gyro_mag = np.sqrt((X[:, :, 3:] ** 2).sum(axis=2))
    signals = np.concatenate(
        [X, acc_mag[:, :, None], gyro_mag[:, :, None]], axis=2
    )                                                      # (windows, 128, 8)

    blocks = [
        signals.mean(axis=1),
        signals.std(axis=1),
        signals.min(axis=1),
        signals.max(axis=1),
        (signals ** 2).mean(axis=1),                       # energy
    ]
    return np.concatenate(blocks, axis=1)                  # (windows, 40)


if __name__ == "__main__":
    X_train, y_train = load_split("train")
    X_test, y_test = load_split("test")

    F_train = window_features(X_train)
    F_test = window_features(X_test)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    np.savez(
        OUT_DIR / "features.npz",
        F_train=F_train, y_train=y_train,
        F_test=F_test, y_test=y_test,
        feature_names=np.array(FEATURE_NAMES),
    )

    print("Feature table (train):", F_train.shape)
    print("Feature table (test): ", F_test.shape)
    print("Any NaN:", bool(np.isnan(F_train).any() or np.isnan(F_test).any()))
    print("First 8 feature names:", FEATURE_NAMES[:8])

    col = FEATURE_NAMES.index("acc_mag_std")
    print("\nacc_mag_std per activity (should match the earlier numbers):")
    for code, name in ACTIVITIES.items():
        print(f"  {name:20s} {F_train[y_train == code, col].mean():.4f}")

    print("\nSaved to", OUT_DIR / "features.npz")