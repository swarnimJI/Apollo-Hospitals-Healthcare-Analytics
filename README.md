# Apollo Hospitals — Appointment & Patient Analytics

An end-to-end healthcare analytics portfolio project using Python, Pandas, Streamlit and Plotly. The project explores appointment operations, no-show behaviour, patient engagement, demographic patterns, financial performance and doctor/service quality.

> **Portfolio note:** This is an independent analytics project using the provided Apollo-style dataset. It is not an official Apollo Hospitals product or endorsed dashboard.

## Dashboard preview

The app opens with a hospital-care welcome page, then provides six segment-wise analysis pages. A fixed sidebar contains segment navigation and context-relevant slicers. KPI cards and interactive Plotly charts update with the selected filters.

{ https://apollo-hospitals-healthcare-analytics-dewwxnquzbiemhheqepbfm.streamlit.app }

## Business problem

Missed appointments can reduce clinical capacity, affect continuity of care and create revenue opportunity costs. The analysis investigates appointment demand, patient attendance patterns, reminder engagement, patient segmentation, financial outcomes and service quality.

## Six analysis segments and 21 business questions

### 1. Business Overview
1. How is appointment volume trending across months and quarters from 2022 to 2024?
2. What is the split of completed, no-show, cancelled and scheduled appointments?
3. Which booking channels drive the highest volume and how does the channel mix look?

### 2. No-Show Analysis
1. Which specialties and cities have the highest and lowest no-show rates?
2. How does booking lead time affect the probability of a no-show?
3. Do evening slots, weekends and longer-lead bookings see higher dropout?
4. Which appointment types and booking channels carry the most no-show risk?

### 3. Reminder & Patient Engagement
1. How much does reminder type reduce no-show rates compared with patients who received no reminders?
2. Does prior no-show history predict future no-show behaviour?
3. Do Apollo members and repeat patients show better attendance than non-members and first-time patients?

### 4. Patient & Demographic Segmentation
1. How do age group, gender and chronic-condition status influence no-show likelihood?
2. Which visit reasons are most common and are some associated with higher dropout?
3. What does the patient age distribution look like within Paediatrics, Gynaecology and Psychiatry?

### 5. Financial Performance
1. How much revenue is being lost to no-shows?
2. How does average revenue vary across specialties and appointment types?
3. Which cities generate the most revenue and what is the payment mode mix?
4. How does insurance coverage affect what patients pay out of pocket?

### 6. Doctor Utilisation & Service Quality
1. Which specialties have the highest and lowest doctor utilisation rates?
2. How long are patients waiting, and does it vary by specialty or time of day?
3. Is there a relationship between consultation duration and patient satisfaction?
4. How does doctor experience relate to the fee charged?

## Repository structure

```text
Apollo_Hospitals_Analytics_Portfolio/
│
├── app.py
├── requirements.txt
├── README.md
├── DATA_DICTIONARY.md
├── FINAL_PROJECT_REPORT.md
├── .gitignore
│
├── data/
│   ├── README.md
│   ├── apollo_appointments_fact.csv   # add locally; excluded from Git
│   └── apollo_doctors_dim.csv         # add locally; excluded from Git
│
├── analysis/
│   └── Apollo_Healthcare_Analysis_ORIGINAL.ipynb
│
└── assets/
    └── dashboard_pictures/
        ├── hospital_care_background.png
        └── README.md
```


<img width="3056" height="5280" alt="swarnimji-apollo-hospitals-healthcare-analytics-diagram" src="https://github.com/user-attachments/assets/10d7ab3c-245d-4a8b-bb89-65f00a233839" />


The original Jupyter notebook is preserved as a separate source-of-analysis file. The Streamlit app is a separate application and does not alter the notebook's code.

## Data files

Place the source CSVs in `data/`:

- `apollo_appointments_fact.csv`
- `apollo_doctors_dim.csv`

You can also upload them from the Streamlit sidebar. The doctors dimension is required for the final doctor experience vs consultation fee analysis.

The `DATA_DICTIONARY.md` documents the known fields and analytical rules. If you have the original supplied data dictionary file, retain it in this repository too and use it as the definitive reference.

## Run locally in VS Code

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add the two CSV files to `data/`

Use the exact filenames shown above.

### 4. Start Streamlit

```bash
streamlit run app.py
```

Streamlit will open the dashboard in your browser.

## Dashboard slicers

Slicers are displayed in the sidebar according to the selected segment. Available filters include:

- Year and month
- City and doctor specialty
- Appointment type and booking channel
- Appointment status and day type
- Time of day
- Reminder type
- Apollo member status and membership type
- Repeat/first visit
- Age group, gender and chronic condition
- Visit reason
- Payment mode and insurance coverage/provider

Only relevant slicers are shown for each segment to avoid clutter.

## Analytical definitions and safeguards

- No-show rate = No-Show appointments / (Completed + No-Show + Cancelled appointments) × 100.
- Scheduled appointments are excluded from no-show-rate denominators.
- The four-way appointment outcome split includes Scheduled.
- Realized revenue is calculated from Completed appointments only.
- The total consultation fee associated with No-Show records is labelled an **estimated fee opportunity**, not confirmed lost revenue.
- Service-quality measures use Completed appointments only.
- Null membership, insurance-provider, chronic-condition and cancellation-reason values may be not applicable; they are not automatically treated as errors.
- Correlation describes association and does not prove causation.

## Customise the dashboard look

Replace `assets/dashboard_pictures/hospital_care_background.png` with your approved hospital banner image. Keep the same filename, or update the path in `app.py`.

The visual asset in this starter project is a generated generic hospital-care scene, not an official Apollo Hospitals photograph or logo. Use only images and logos you have permission to publish. The app uses a text brand mark by default.

## Deploy on GitHub and Streamlit Community Cloud

1. Create a GitHub repository, for example `apollo-hospitals-analytics`.
2. Copy the project folder into the repository.
3. Review `.gitignore`. The appointment and doctor CSV files are excluded by default.
4. Commit and push the code:

```bash
git init
git add .
git commit -m "Build Apollo Hospitals analytics dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/apollo-hospitals-analytics.git
git push -u origin main
```

5. Open Streamlit Community Cloud and connect your GitHub account.
6. Choose the repository, branch `main`, and main file path `app.py`.
7. Deploy the app.

### Important deployment data note

The public app will not have your local `data/` files because they are excluded from Git. For a portfolio-safe public demo, use a synthetic/anonymised dataset that is approved for public release, or configure an approved private data source. Do not commit real patient-level or identifiable health information to a public repository.

## Suggested GitHub project description

`Interactive healthcare analytics dashboard exploring appointment trends, no-show risk, patient engagement, financial performance and doctor service quality using Python, Streamlit and Plotly.`

## Skills demonstrated

- Python and Pandas data analysis
- Data cleaning and validation
- Exploratory data analysis
- Grouping, aggregation and rate calculations
- Data visualisation and dashboard design
- Business interpretation
- Healthcare operations analytics
- Interactive app development
- Git and GitHub project deployment



<img width="1466" height="747" alt="Screenshot 2026-12-28 212049" src="https://github.com/user-attachments/assets/f6960deb-b568-4ded-9d42-3d927867de42" />


<img width="1152" height="842" alt="Screenshot 2026-12-28 212531" src="https://github.com/user-attachments/assets/61f70a98-3c48-4889-849b-efe7d6d84d5b" />

