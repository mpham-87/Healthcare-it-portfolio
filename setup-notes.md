## OpenEMR Deployment

# Cedar Grove Clinic — Lab Setup Notes

## Environment

- Setup date: December 4, 2026
- Operating system: macOS
- IDE: Visual Studio Code
- Version control: Git and GitHub
- Docker version: 29.6.1
- Docker Compose version: 5.3.0
- EHR application: OpenEMR
- OpenEMR version: Pending installation
- Installation method: Docker Compose
- Database: Pending configuration
- Access permissions: Pending verification

## Installation Progress

- [x] Created GitHub repository
- [x] Cloned repository locally
- [x] Created portfolio directory structure
- [x] Created project README
- [x] Installed Docker Desktop
- [x] Verified Docker and Docker Compose versions
- [ ] Verified Docker engine
- [ ] Installed OpenEMR
- [ ] Verified application access
- [ ] Verified administrator permissions

## Privacy and Security

This environment is intended for local educational use only. All patient information and clinical scenarios will be fictional. The EHR will not be publicly accessible, and credentials will not be committed to GitHub.

## Installation and Troubleshooting Log

Installation observations, errors, resolutions, and verification results will be documented here.

**Date:** December 4, 2026

### Environment Configuration

- OpenEMR version: 8.4.1
- Database: MariaDB 11.8
- Docker version: 29.6.1
- Docker Compose version: 5.3.0
- Deployment method: Docker Compose
- Application URL: https://localhost:8443
- Hosting environment: Local macOS

### Deployment Verification

- Docker engine verified successfully.
- Docker Compose configuration passed validation.
- OpenEMR and MariaDB images downloaded successfully.
- Both application and database containers started.
- MariaDB passed its health check.
- Persistent storage volumes created successfully.
- Application ports restricted to localhost.
- Credentials stored in a private .env file excluded by .gitignore.

### Pending Verification

- Successful application login
- Administrator permissions
- Available clinical workflows and navigation

## Administrative Access Verification

### Administrative Navigation

The administrator account successfully displayed the following administrative menu options:

- Config
- Clinic
- Patients
- Practice
- Coding
- Forms
- Documents
- System
- Users
- Address Book
- ACL (Access Control List)

### Verification Status

- Administrator authentication: Passed
- Administrative menu visibility: Passed
- User management access: Pending verification
- Configuration access: Pending verification
- Role-based access control: Pending verification

No system configuration changes were performed during initial environment verification.

### User Management Verification

- Navigation path: Admin → Users
- User management page: Successfully accessed
- Administrator account: Authorized
- Add User function: Available in the interface
- Multifactor authentication: Not enabled
- Failed login counter: 0
- Configuration access: Pending verification
- Role-based access control: Pending testing

### Result

User management access was successfully verified. No user accounts or permissions were modified during this verification.

### Global Configuration Verification

- Navigation path: Admin → Config
- Configuration page access: Successfully verified
- Configuration categories: Available
- Save function: Visible but not tested
- System configuration changes: None

### Open Issue — INC-001

- Issue: Application calendar date differs from local computer date.
- Expected result: Calendar defaults to the current local date.
- Actual result: OpenEMR displayed December 5, 2026, while the local computer displayed December 4, 2026.
- Potential cause: Application or container time zone mismatch.
- Root cause: Pending investigation.
- Potential impact: Incorrect appointment dates or documentation timestamps.
- Status: Open.

### CHG-01 — Time Zone Configuration

- Related incident: INC-001
- Change date: December 4, 2026
- Configuration path: Admin → Config → Locale → Time Zone
- Original setting: Unassigned
- New setting: America/Los_Angeles
- Reason: Align the EHR calendar with the clinic's local time zone.
- Expected result: Calendar displays the correct local date.
- Actual result: Calendar successfully displayed Friday, December 4, 2026, following the configuration change.
- Validation method: Saved configuration, logged out, logged back in, and verified calendar date.
- Pre-change evidence: 05-timezone-before.png
- Post-change evidence: 06-timezone-after.png
- Rollback procedure: Restore the original time zone setting and restart the user session.
- Limitations: Appointment and encounter timestamps require additional validation.
- Test result: Pass — calendar date verification
- Change status: Completed
- Incident status: Resolved

## Synthetic Dataset Generation

**Date:** December 4, 2026

### Method

Synthetic healthcare records were generated programmatically using Python and pandas. A fixed random seed and reference date were used to support reproducibility.

### Results

- 30 fictional patients
- 2 fictional providers
- 20 fictional referrals
- 60 fictional appointments

### Appointment Distribution

- Completed: 35
- Cancelled: 10
- No-show: 10
- Scheduled: 5

### Validation Results

- Patient record count: Passed
- Unique patient identifiers: Passed
- Referral record count: Passed
- Referral referential integrity: Passed
- Appointment record count: Passed
- Unique appointment identifiers: Passed
- Appointment referential integrity: Passed
- Appointment date validation: Passed
- Healthcare exception verification: Passed

### Deliverables

- synthetic-data/generate_data.py
- synthetic-data/patients.csv
- synthetic-data/providers.csv
- synthetic-data/referrals.csv
- synthetic-data/appointments.csv
- synthetic-data/data-dictionary.md

All records are fictional and intended exclusively for educational simulation.