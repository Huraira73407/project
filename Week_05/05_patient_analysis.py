import numpy as np

patient_data = np.array([
    [101, 45, 38.5, 100, 92],
    [102, 23, 36.8, 75, 98],
    [103, 67, 39.1, 110, 89],
    [104, 54, 37.0, 80, 96],
    [105, 34, 38.0, 95, 93],
    [106, 72, 36.5, 70, 97],
], dtype=float)


# 1. Display shape, dimensions, size, and data type

print("Shape:", patient_data.shape)
print("Dimensions:", patient_data.ndim)
print("Size:", patient_data.size)
print("Data type:", patient_data.dtype)


# 2. Extract patient IDs and clinical features

patient_ids = patient_data[:, 0]
clinical_features = patient_data[:, 1:]

print("\nPatient IDs:")
print(patient_ids)

print("\nClinical features:")
print(clinical_features)


# 3. Calculate average age and mean of every clinical feature

average_age = patient_data[:, 1].mean()
feature_means = clinical_features.mean(axis=0)

print("\nAverage age:", average_age)
print("Mean of clinical features:", feature_means)


# 4. Select patients older than 60, hotter than 38 °C,
# and below 94% oxygen

selected_patients = patient_data[
    (patient_data[:, 1] > 60) &
    (patient_data[:, 2] > 38) &
    (patient_data[:, 4] < 94)
]

print("\nSelected patients:")
print(selected_patients)


# 5. Create high_risk_mask and report count and IDs

high_risk_mask = (patient_data[:, 2] > 38) & (patient_data[:, 4] < 94)

high_risk_count = high_risk_mask.sum()
high_risk_ids = patient_data[high_risk_mask, 0].astype(int)

print("\nHigh-risk count:", high_risk_count)
print("High-risk IDs:", high_risk_ids)


# 6. Normalize only clinical features

feature_min = clinical_features.min(axis=0)
feature_max = clinical_features.max(axis=0)

normalized_features = (
    (clinical_features - feature_min) /
    (feature_max - feature_min)
)

print("\nNormalized clinical features:")
print(normalized_features)


# Required tests

print("\nTests:")

print("Normalized feature shape:", normalized_features.shape)
print("All values between 0 and 1:",
      np.all((normalized_features >= 0) & (normalized_features <= 1)))

print("Original patient_data remains unchanged:")
print(patient_data)

print("High-risk IDs are integers:",
    np.issubdtype(high_risk_ids.dtype, np.integer))
np.save("week05/data/patient_data.npy", patient_data) 
loaded_npy = np.load("week05/data/patient_data.npy") 
np.savetxt("week05/output/normalized_features.csv", normalized_features, delimiter=",", fmt="%.4f") 
loaded_csv = np.loadtxt("week05/output/normalized_features.csv", delimiter=",") 