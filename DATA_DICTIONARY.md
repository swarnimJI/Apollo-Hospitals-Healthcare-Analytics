# Apollo Hospitals Project — Data Dictionary

This dictionary is reconstructed from the project brief and the analysis notebook context. The original supplied dictionary should be kept alongside this file if you have it; this version is a practical field guide for the dashboard.

## Source tables

| File | Grain | Known size | Purpose |
|---|---|---:|---|
| `apollo_appointments_fact.csv` | One row per appointment event | 75,000 rows × 52 columns | Appointment, patient, attendance, revenue and service-quality measures |
| `apollo_doctors_dim.csv` | One row per doctor | 320 rows × 15 columns | Doctor profile, experience, fee, rating and availability |

**Join key:** `doctor_id`. The notebook uses a left join from appointments to doctors.

## Appointment fact table fields

| Field | Meaning / use |
|---|---|
| `appointment_id` | Unique appointment identifier |
| `patient_id` | Patient identifier |
| `doctor_id` | Doctor identifier; joins to doctor dimension |
| `appointment_date` | Appointment date |
| `appointment_day` | Day name |
| `appointment_day_of_week` | Monday=0 through Sunday=6 |
| `appointment_month` | Month number |
| `appointment_quarter` | Quarter label (Q1–Q4) |
| `appointment_year` | Appointment year (2022–2024) |
| `appointment_hour` | Appointment hour |
| `appointment_minute` | Appointment minute |
| `time_slot` | Appointment time slot |
| `time_of_day` | Morning, Afternoon or Evening |
| `booking_date` | Date the appointment was booked |
| `booking_lead_days` | Days between booking and appointment; 0 includes walk-ins; capped at 30 |
| `booking_channel` | Apollo App, Website, Call Centre, Walk-In or Partner App |
| `appointment_type` | In-Clinic, Video Consult or Home Visit |
| `specialty` | Medical specialty |
| `city` | Appointment city |
| `state` | State |
| `hospital_name` | Hospital/location name |
| `patient_age` | Patient age |
| `age_group` | Patient age band |
| `patient_gender` | Patient gender category |
| `patient_city_tier` | Patient city tier |
| `patient_chronic_condition` | Chronic-condition indicator/category |
| `apollo_member` | Membership flag (0=non-member, 1=member) |
| `membership_type` | Membership category; null may mean not applicable |
| `reminder_type` | Reminder channel combination, including no reminder |
| `reminders_sent` | Number of reminders sent |
| `patient_prior_visits` | Patient's prior visit count |
| `patient_prior_no_shows` | Patient's prior no-show count |
| `is_first_visit` | First-visit indicator |
| `repeat_visit` | Repeat-visit indicator |
| `visit_reason` | Reason for the appointment |
| `appointment_status` | Completed, No-Show, Cancelled or Scheduled |
| `no_show` | Yes/No/N/A status label |
| `no_show_flag` | Numeric no-show flag; 1 means No-Show, 0 means not a no-show |
| `cancellation_reason` | Cancellation reason; null may mean not applicable |
| `consultation_fee` | Consultation fee |
| `discount_pct` | Discount percentage |
| `actual_fee_charged` | Fee charged after applicable discount |
| `insurance_coverage` | Insurance coverage category/flag |
| `insurance_provider` | Insurance provider; null may mean not applicable |
| `insurance_covered_amount` | Amount covered by insurance |
| `patient_out_of_pocket` | Patient-paid amount |
| `revenue_realized` | Revenue realized; non-completed rows are zero in this project data |
| `payment_mode` | Payment mode |
| `wait_time_minutes` | Patient waiting time; populated for completed visits |
| `consultation_duration_min` | Consultation duration; populated for completed visits |
| `patient_satisfaction_score` | Satisfaction score; populated for completed visits |
| `doctor_utilization_pct` | Doctor utilisation percentage; populated for completed visits |

## Doctor dimension fields

| Field | Meaning / use |
|---|---|
| `doctor_id` | Unique doctor identifier; join key |
| `doctor_name` | Doctor name |
| `specialty` | Doctor specialty |
| `qualification` | Qualification |
| `experience_years` | Years of experience |
| `city` | Doctor's city |
| `state` | Doctor's state |
| `hospital_name` | Hospital |
| `consultation_fee` | Doctor dimension consultation fee |
| `rating` | Doctor rating |
| `total_reviews` | Number of reviews |
| `available_days` | Available days |
| `avg_slot_duration_min` | Average appointment slot duration |
| `accepts_insurance` | Insurance acceptance flag |
| `teleconsult_enabled` | Teleconsult availability flag |

## Analytical rules used in this project

1. **No-show rate denominator:** include Completed + No-Show + Cancelled. Exclude Scheduled because the appointment outcome is not final.
2. **Outcome distribution:** include all four statuses, including Scheduled.
3. **Revenue:** analyse `revenue_realized` on Completed appointments only.
4. **No-show fee opportunity:** summing `consultation_fee` on No-Show rows is an estimate of potential fee opportunity, not confirmed lost revenue.
5. **Service quality:** use Completed appointments only because waiting time, duration, satisfaction and utilisation are not populated for non-completed rows.
6. **Null semantics:** nulls in `membership_type`, `patient_chronic_condition`, `insurance_provider` and `cancellation_reason` may mean not applicable, not missing. Do not automatically drop these rows.
7. **Doctor join:** left join appointment records to the doctor dimension on `doctor_id`; verify doctor IDs are unique before merging.
8. **Correlation:** correlation is descriptive, not causal.

## Validation before publishing

- Confirm appointment IDs are unique.
- Confirm doctors dimension has one row per `doctor_id`.
- Confirm the merge does not multiply appointment rows.
- Check missing values and invalid dates.
- Compare Streamlit KPIs and charts with the outputs in the original notebook.
