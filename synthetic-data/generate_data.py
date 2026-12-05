
import pandas as pd
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

OUTPUT_DIR = Path(__file__).resolve().parent

# Generate 30 fictional patients

patients = []

insurance_types = [
    "Commercial",
    "Medicare",
    "Medicaid",
    "Self-pay"
]

for i in range(1, 31):
    patients.append({
        "patient_id": f"P{i:03d}",
        "birth_year": random.randint(1945, 2005),
        "insurance_type": random.choice(insurance_types)
    })

patients_df = pd.DataFrame(patients)

patients_df.to_csv(
    OUTPUT_DIR / "patients.csv",
    index=False
)

print(patients_df.head())
print(f"Total patients: {len(patients_df)}")

# Validate patient data

assert len(patients_df) == 30
assert patients_df["patient_id"].is_unique
assert not patients_df.isnull().any().any()

print("Patient validation passed.")


# Generate two fictional providers

providers = [
    {
        "provider_id": "PR001",
        "specialty": "Family Medicine"
    },
    {
        "provider_id": "PR002",
        "specialty": "Internal Medicine"
    }
]

providers_df = pd.DataFrame(providers)

providers_df.to_csv(
    OUTPUT_DIR / "providers.csv",
    index=False
)

print(f"Total providers: {len(providers_df)}")



# Generate 20 fictional referrals

referrals = []

REFERENCE_DATE = date(2026, 12, 4)

referral_statuses = [
    "open",
    "awaiting authorization",
    "authorized",
    "closed"
]

for i in range(1, 21):

    patient_id = random.choice(
        patients_df["patient_id"].tolist()
    )

    received_date = REFERENCE_DATE - timedelta(
        days=random.randint(10, 90)
    )

    status = referral_statuses[(i - 1) % 4]

    if status == "awaiting authorization":
        auth_expiry = None
    else:
        auth_expiry = received_date + timedelta(
            days=random.choice([30, 60, 90])
        )

    referrals.append({
        "referral_id": f"R{i:03d}",
        "patient_id": patient_id,
        "received_date": received_date,
        "status": status,
        "auth_expiry": auth_expiry
    })

referrals_df = pd.DataFrame(referrals)

referrals_df.to_csv(
    OUTPUT_DIR / "referrals.csv",
    index=False
)

# Validate referral data

assert len(referrals_df) == 20
assert referrals_df["referral_id"].is_unique

assert referrals_df["patient_id"].isin(
    patients_df["patient_id"]
).all()

print(f"Total referrals: {len(referrals_df)}")
print("Referral validation passed.")


# Generate 60 fictional appointments

appointments = []

appointment_statuses = (
    ["completed"] * 35
    + ["cancelled"] * 10
    + ["no-show"] * 10
    + ["scheduled"] * 5
)

random.shuffle(appointment_statuses)

# Reserve open referrals for backlog reporting.
# Exclude referrals awaiting authorization from booking.

eligible_referrals = referrals_df[
    referrals_df["status"].isin(["authorized", "closed"])
].to_dict("records")

for i, status in enumerate(appointment_statuses, start=1):

    referral_id = None

    # Link approximately half of appointments to referrals

    if i % 2 == 0:

        eligible = [
            r for r in eligible_referrals
            if r["status"] != "closed"
            or status == "completed"
        ]

        referral = random.choice(eligible)

        referral_id = referral["referral_id"]
        patient_id = referral["patient_id"]
        earliest_booking = referral["received_date"]

    else:

        patient_id = random.choice(
            patients_df["patient_id"].tolist()
        )

        earliest_booking = (
            REFERENCE_DATE - timedelta(days=90)
        )

    provider_id = random.choice(
        providers_df["provider_id"].tolist()
    )

    # Determine visit date based on appointment status

    if status == "scheduled":

        visit_date = REFERENCE_DATE + timedelta(
            days=random.randint(1, 30)
        )

    else:

        available_days = (
            REFERENCE_DATE - earliest_booking
        ).days

        visit_date = earliest_booking + timedelta(
            days=random.randint(1, available_days)
        )

    # Booking must occur before or on the visit date

    booking_window = (
        visit_date - earliest_booking
    ).days

    booked_date = earliest_booking + timedelta(
        days=random.randint(
            0, min(booking_window, 
                   (REFERENCE_DATE - earliest_booking).days)
        )
    )

    appointments.append({
        "appointment_id": f"A{i:03d}",
        "patient_id": patient_id,
        "referral_id": referral_id,
        "provider_id": provider_id,
        "booked_date": booked_date,
        "visit_date": visit_date,
        "status": status
    })

appointments_df = pd.DataFrame(appointments)

appointments_df.to_csv(
    OUTPUT_DIR / "appointments.csv",
    index=False
)

print(f"Total appointments: {len(appointments_df)}")

print("\nAppointment status distribution:")
print(appointments_df["status"].value_counts())


# Validate appointment data

assert len(appointments_df) == 60
assert appointments_df["appointment_id"].is_unique

# Validate patient IDs

assert appointments_df["patient_id"].isin(
    patients_df["patient_id"]
).all()

# Validate provider IDs

assert appointments_df["provider_id"].isin(
    providers_df["provider_id"]
).all()

# Validate referral IDs

linked_appointments = appointments_df.dropna(
    subset=["referral_id"]
)

assert linked_appointments["referral_id"].isin(
    referrals_df["referral_id"]
).all()

# Verify referrals belong to the correct patients

merged = linked_appointments.merge(
    referrals_df,
    on="referral_id",
    suffixes=("_appointment", "_referral")
)

assert (
    merged["patient_id_appointment"]
    == merged["patient_id_referral"]
).all()

# Validate appointment dates

assert (
    appointments_df["booked_date"]
    <= appointments_df["visit_date"]
).all()

assert (
    merged["received_date"]
    <= merged["booked_date"]
).all()

assert (
    appointments_df.loc[
        appointments_df["status"] == "scheduled",
        "visit_date"
    ] > REFERENCE_DATE
).all()

print("\nAll appointment validations passed.")
print("Synthetic dataset generation complete.")


# Verify healthcare workflow exceptions

expired_authorizations = merged[
    merged["auth_expiry"].notna()
    & (merged["visit_date"] > merged["auth_expiry"])
]

open_referrals = referrals_df[
    (referrals_df["status"] == "open")
    & ~referrals_df["referral_id"].isin(
        appointments_df["referral_id"]
    )
]

missing_authorizations = referrals_df[
    referrals_df["auth_expiry"].isna()
]

print("\nHealthcare exception scenarios:")

print(
    "Appointments after authorization expiration:",
    len(expired_authorizations)
)

print(
    "Open referrals without appointments:",
    len(open_referrals)
)

print(
    "Referrals missing authorization dates:",
    len(missing_authorizations)
)

print(
    "Appointments without referrals:",
    appointments_df["referral_id"].isna().sum()
)

# Verify required scenarios exist

assert len(expired_authorizations) > 0
assert len(open_referrals) > 0
assert len(missing_authorizations) > 0

print("Required exception scenarios verified.")


