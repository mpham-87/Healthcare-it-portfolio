# Cedar Grove Clinic — Data Dictionary

## Dataset Overview

This dataset represents a fictional outpatient clinic and was generated using Python and pandas for an independent healthcare IT simulation.

- Reference date: December 4, 2026
- Random seed: 42
- Patients: 30
- Providers: 2
- Referrals: 20
- Appointments: 60

All records are synthetic. Examples below are illustrative.

## 1. Patients — patients.csv

| Column | Data Type | Description | Example |
|---|---|---|---|
| patient_id | TEXT | Unique patient identifier (primary key) | P001 |
| birth_year | INTEGER | Patient's year of birth | 1985 |
| insurance_type | TEXT | Insurance coverage category | Commercial |

Allowed insurance categories: Commercial, Medicare, Medicaid, Self-pay.

## 2. Providers — providers.csv

| Column | Data Type | Description | Example |
|---|---|---|---|
| provider_id | TEXT | Unique provider identifier (primary key) | PR001 |
| specialty | TEXT | Provider's medical specialty | Family Medicine |

## 3. Referrals — referrals.csv

| Column | Data Type | Description | Example |
|---|---|---|---|
| referral_id | TEXT | Unique referral identifier (primary key) | R001 |
| patient_id | TEXT | Associated patient identifier (foreign key) | P001 |
| received_date | DATE | Date referral was received | 2026-10-01 |
| status | TEXT | Current referral workflow status | open |
| auth_expiry | DATE | Authorization expiration date; nullable | 2026-12-01 |

Allowed referral statuses:

- open
- awaiting authorization
- authorized
- closed

## 4. Appointments — appointments.csv

| Column | Data Type | Description | Example |
|---|---|---|---|
| appointment_id | TEXT | Unique appointment identifier (primary key) | A001 |
| patient_id | TEXT | Associated patient identifier (foreign key) | P001 |
| referral_id | TEXT | Associated referral identifier; nullable foreign key | R001 |
| provider_id | TEXT | Assigned provider identifier (foreign key) | PR001 |
| booked_date | DATE | Date appointment was booked | 2026-10-10 |
| visit_date | DATE | Scheduled date of service | 2026-10-25 |
| status | TEXT | Appointment outcome or current status | completed |

Allowed appointment statuses:

- completed
- cancelled
- no-show
- scheduled

## 5. Data Relationships

- One patient may have multiple referrals.
- One patient may have multiple appointments.
- One provider may have multiple appointments.
- One referral may have zero or multiple appointments.
- An appointment may exist without a referral.

## 6. Data Quality Rules

- All primary keys must be unique.
- Foreign keys must reference existing records.
- Appointment and referral patient identifiers must match.
- Booking dates must not occur after visit dates.
- Referral-linked appointments must not be booked before referral receipt.
- Scheduled appointments must occur after the dataset reference date.
- Dates use the ISO YYYY-MM-DD format.

## 7. Intentional Workflow Exceptions

The dataset is designed to support analysis of:

- Expired authorizations
- Missing authorization dates
- Referral scheduling backlogs
- Appointment cancellations
- Patient no-shows

These scenarios represent simulated operational issues.

## 8. Limitations

This dataset is not representative of actual clinical populations or healthcare performance benchmarks. Insurance eligibility is not independently verified.

The dataset is maintained separately from the OpenEMR database and has not been imported into OpenEMR.