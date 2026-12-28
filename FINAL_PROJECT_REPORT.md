# Final Project Report
## Apollo Hospitals — Appointment & Patient Analytics

### 1. Executive summary

This project analyses 75,000 appointment records from 2022–2024 to understand appointment demand, patient attendance, reminder engagement, patient demographics, revenue and doctor/service quality. The analysis combines an appointment fact table with a 320-doctor dimension table for doctor-level attributes.

The project contains six segments and 21 business questions. Python and Pandas were used for data inspection, filtering, aggregation and analysis; Matplotlib/Seaborn were used for exploratory visuals in the notebook; Streamlit and Plotly provide an interactive dashboard layer.

### 2. Dataset overview

| Dataset | Records | Grain |
|---|---:|---|
| Appointment fact | 75,000 | One row per appointment |
| Doctor dimension | 320 | One row per doctor |

The doctor dimension is joined to the appointment table using `doctor_id`. The notebook's saved output shows 55,275 completed appointments used in the doctor experience and fee analysis.

### 3. Business questions covered

#### Segment 1 — Business Overview
- Monthly and quarterly appointment volume trends.
- Appointment outcome split.
- Booking channel contribution.

#### Segment 2 — No-Show Analysis
- No-show rates by specialty and city.
- Booking lead time and no-show risk.
- Time-of-day, weekday/weekend and lead-time comparisons.
- Appointment type and booking channel risk.

#### Segment 3 — Reminder & Patient Engagement
- Reminder-type comparison.
- Prior no-show history and future attendance.
- Member/non-member and repeat/first-visit attendance.

#### Segment 4 — Patient & Demographic Segmentation
- Age, gender and chronic-condition attendance patterns.
- Visit reason frequency and dropout rates.
- Age distribution in Paediatrics, Gynaecology and Psychiatry.

#### Segment 5 — Financial Performance
- Estimated fee opportunity associated with no-shows.
- Average revenue by specialty and appointment type.
- Revenue by city and payment mode.
- Insurance and out-of-pocket payment comparisons.

#### Segment 6 — Doctor Utilisation & Service Quality
- Doctor utilisation by specialty.
- Waiting time by specialty and time of day.
- Consultation duration and satisfaction relationship.
- Doctor experience and consultation fee relationship.

### 4. Key findings available from the notebook and shared analysis

#### Appointment overview
- Total appointments: 75,000.
- Appointment volume by year in the notebook output:
  - 2022: 24,868
  - 2023: 25,054
  - 2024: 25,078
- Outcome split from notebook output:
  - Completed: 73.70%
  - No-Show: 15.45%
  - Cancelled: 7.72%
  - Scheduled: 3.13%
- Booking channel mix:
  - Apollo App: 45.39%
  - Website: 24.73%
  - Call Centre: 14.93%
  - Walk-In: 10.00%
  - Partner App: 4.95%

#### No-show analysis
Notebook output showed:
- Psychiatry had a 24.52% no-show rate among specialties in the saved output.
- Neurology had a 10.69% no-show rate among specialties in the saved output.
- City rates included Lucknow at 17.19%, Mumbai at 17.04%, Delhi at 16.86%, and Pune at 13.30%.
- The analysis denominator excludes Scheduled appointments and includes Completed, No-Show and Cancelled records.

#### Reminder and patient engagement
Values shared during the analysis:
| Reminder group | No-shows | Appointments | No-show rate |
|---|---:|---:|---:|
| No reminder | 3,311 | 10,977 | 30.16% |
| SMS + WhatsApp | 3,414 | 25,273 | 13.51% |
| SMS + WhatsApp + Call | 2,496 | 21,875 | 11.41% |
| SMS only | 2,363 | 14,527 | 16.27% |

Compared with the no-reminder group, the observed no-show rate was lower by 18.75 percentage points for SMS + WhatsApp + Call, 16.65 percentage points for SMS + WhatsApp and 13.90 percentage points for SMS only. These are descriptive comparisons and do not establish that reminders alone caused the difference.

Membership values shared during the analysis:
- Non-members: 9,530 no-shows / 56,428 appointments = 16.89%.
- Members: 2,054 no-shows / 16,224 appointments = 12.66%.
- The member group had a 4.23 percentage-point lower observed no-show rate.

#### Financial performance
Values shared during the analysis:
- Actual realized revenue: ₹73,893,798 (approximately ₹7.39 crore).
- Sum of consultation fees associated with no-show appointments: ₹19,725,460 (approximately ₹1.97 crore).
- Average consultation fee for no-show appointments: ₹1,702.82.
- The ₹1.97 crore is an estimated potential fee opportunity, not confirmed lost revenue. It assumes no-show appointments would otherwise have attended and paid; actual recoverability is unknown.

Notebook output for completed appointments showed:
- Completed appointments: 55,275.
- Total consultation fee: ₹89,826,000.
- Total insurance-covered amount: ₹12,376,231.
- Total patient out-of-pocket amount: ₹73,893,798.

#### Doctor experience and fee
The notebook's final analysis showed:
- Completed appointments in the doctor fee analysis: 55,275.
- Doctor experience mean: 15.55 years.
- Median experience: 16 years.
- Range: 2 to 31 years.
- Pearson correlation between experience and consultation fee: 0.277.

This indicates a weak-to-moderate positive linear association in this dataset: higher experience tends to be associated with higher consultation fees, but experience alone does not explain fee differences. Specialty, qualifications, location and other pricing factors may also matter.

### 5. Analytical methodology

1. Loaded the appointment and doctor CSV files using Pandas.
2. Inspected dataset shape, columns, data types, missing values and duplicate identifiers.
3. Converted appointment dates to datetime.
4. Used `appointment_status` to define analysis populations.
5. Used groupby aggregations to calculate appointment counts, no-show counts, rates, average fees and revenue.
6. Used visualisations to compare trends and segments.
7. Merged doctor attributes by `doctor_id` for doctor experience analysis.
8. Built an interactive Streamlit interface with segment navigation, filters, KPIs and Plotly charts.

### 6. Data and interpretation limitations

- The analysis is observational. It identifies patterns and associations, not causal effects.
- Reminder-type comparisons may be affected by differences in patient mix, appointment type, booking lead time or operational workflows.
- The no-show fee opportunity is an estimate, not a booked or confirmed revenue loss.
- Service-quality fields are only populated for completed appointments, so these measures describe completed visits rather than all scheduled demand.
- Null values in membership, chronic-condition, insurance-provider and cancellation-reason fields may mean not applicable.
- Doctor experience and fee correlation is not evidence that experience directly causes higher fees.
- The original data dictionary should be retained as the definitive schema reference.

### 7. Recommendations for hospital operations

1. Investigate high no-show specialties and locations to identify workflow-specific causes.
2. Evaluate reminder strategies with controlled tests and compare like-for-like patient groups before claiming causal impact.
3. Consider targeted confirmation or follow-up workflows for patients with prior no-show history.
4. Review appointment timing and lead-time patterns to identify opportunities for better slot allocation.
5. Use revenue and insurance dashboards to monitor payment mix and patient out-of-pocket burden.
6. Monitor utilisation and waiting time together so capacity improvements do not reduce patient experience.
7. Use doctor experience alongside specialty and qualification when studying fee patterns.

### 8. Conclusion

The project demonstrates an end-to-end healthcare analytics workflow: data inspection, cleaning checks, business-question-led EDA, aggregation, visualisation, interpretation and dashboard development. The interactive dashboard makes the analysis easier to explore by year, month, city, specialty, appointment type, booking channel and other segment-specific filters.

The strongest portfolio value is the connection between technical analysis and operational questions: appointment access, attendance behaviour, patient engagement, revenue visibility and service quality.
