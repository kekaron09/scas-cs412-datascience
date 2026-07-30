"""
CS 412: Fundamentals of Data Science
Laboratory Exercise 2 - Multi-Source Ingestion & Slicing

Student Name: Ronald Kekalainen
Date: July 30, 2026
"""

import pandas as pd

print("=" * 70)
print("TASK 1: MULTI-SOURCE DATA INGESTION & STRUCTURAL INSPECTION")
print("=" * 70)

# Step 1.1: Read CSV
df_students = pd.read_csv("students.csv")

print("[SUCCESS] Loaded 'students.csv' successfully.")
print(f" - Shape: {df_students.shape} (Rows, Columns)")

# Step 1.2: Read JSON
df_enrollments = pd.read_json("enrollments.json")

print("[SUCCESS] Loaded 'enrollments.json' successfully.")
print(f" - Shape: {df_enrollments.shape} (Rows, Columns)")

# Step 1.3: Merge DataFrames
df_merged = pd.merge(df_students, df_enrollments, on="student_id")

# Step 1.4: Set student_id as index
df_merged.set_index("student_id", inplace=True)

print("\n--- MERGED DATAFRAME PREVIEW ---")
print(df_merged.head(4))

print("\n--- COLUMN DATA TYPES ---")
print(df_merged.dtypes)

print("=" * 70)

##########################################################

print("\n" + "=" * 70)
print("TASK 2: PRECISION INDEX SLICING (.loc vs .iloc)")
print("=" * 70)

# Method A (.loc)
slice_label = df_merged.loc[
    "ST-102":"ST-105",
    ["full_name", "program", "gpa"]
]

print("Method A Output (.loc['ST-102':'ST-105']):")
print(slice_label)

# Method B (.iloc)
slice_pos = df_merged.iloc[
    1:5,
    0:3
]

print("\nMethod B Output (.iloc[1:5,0:3]):")
print(slice_pos)

assert slice_label.equals(slice_pos), "[ERROR] Slices do not match!"

print("\n[VERIFICATION PASSED] .loc[] and .iloc[] extractions are strictly identical.")

print("=" * 70)

##########################################################

print("\n" + "=" * 70)
print("TASK 3: MULTI-CONDITION BOOLEAN DEMOGRAPHIC FILTERING")
print("=" * 70)

mask_program = df_merged["program"].isin(["BSIT", "BSCS"])

mask_gpa = df_merged["gpa"] >= 3.65

mask_attendance = df_merged["attendance_pct"] >= 90.0

mask_no_discipline = ~df_merged["disciplinary_flag"]

composite_mask = (
    mask_program &
    mask_gpa &
    mask_attendance &
    mask_no_discipline
)

honor_roll_candidates = df_merged.loc[
    composite_mask,
    ["full_name", "program", "gpa", "attendance_pct"]
]

print("ACADEMIC HONOR ROLL QUALIFIED CANDIDATES:")

print(honor_roll_candidates)

print(f"\nTotal Candidates Isolated: {len(honor_roll_candidates)} out of {len(df_merged)}")

print("=" * 70)

##########################################################

print("\n" + "=" * 70)
print("TASK 4: PROGRAM AGGREGATION & SUBSET EXPORT")
print("=" * 70)

program_summary = df_merged.groupby("program")[
    ["gpa", "midterm_score", "attendance_pct"]
].mean()

print("PROGRAM-LEVEL MEAN METRICS:")

print(program_summary.round(2))

output_filename = "honor_roll_filtered.csv"

honor_roll_candidates.to_csv(output_filename)

print(f"\n[SUCCESS] Exported filtered dataset subset to '{output_filename}'.")

print("=" * 70)