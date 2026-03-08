# CRM Workflow Analytics API

A backend API built with **Python + Flask + MySQL** for the Operations Manager Dashboard.

---

## What is this project?

This program runs on your computer like a server.
Other apps (like Postman or a dashboard) can send requests to it and get data back.

It stores workflow cases in a MySQL database and helps managers see:
- How many cases are in each stage (Qualification, Approval etc.)
- How long cases are taking in each stage
- Which stages are too slow or too crowded **(bottlenecks)**
- A summary of everything for a dashboard

---

## Project Structure

```
project/
├── app.py                   
├── config.py               
├── requirements.txt         
│
├── database/
│   └── db.py                
│
├── models/
│   └── workflow_model.py    
│
├── routes/
│   └── workflow_routes.py  
│
├── services/
│   └── workflow_service.py  
│
└── utils/
    └── helpers.py           
```

---

## How to Run — Step by Step

### Step 1 — Install MySQL


### Step 2 — Set your password in config.py

Change `your_password` to the password you set when installing MySQL. Save the file.

---

### Step 3 — Install Python packages

Open Command Prompt, go to your project folder, and run:

```bash
cd path\to\your\project
pip install -r requirements.txt
```


---

### Step 4 — Start the server

```bash
python app.py





### Test 1 — Add a workflow case (POST)




{
  "case_id": "CASE001",
  "workflow_type": "Sales",
  "team": "Team A",
  "region": "North",
  "current_stage": "Qualification",
  "stage_entry_time": "2024-01-15T09:00:00",
  "stage_exit_time": "2024-01-15T17:00:00",
  "case_creation_date": "2024-01-15T08:00:00"
}
```

You should get back:

```json
{
  "status": "success",
  "message": "Workflow case created successfully",
  "data": { "id": 1 }
}
```

---

### Test 2 — Stage Metrics (GET)

1. Set method to **GET**
2. URL: `http://127.0.0.1:5000/api/metrics/stages`
3. Click **Send**


---

### Test 3 — Bottleneck Detection (GET)

1. Set method to **GET**
2. URL: `http://127.0.0.1:5000/api/metrics/bottlenecks`
3. Click **Send**

---

### Test 4 — Summary (GET)

1. Set method to **GET**
2. URL: `http://127.0.0.1:5000/api/metrics/summary`
3. Click **Send**

---

## How Bottleneck Detection Works

A stage is flagged as a **bottleneck** if either of these is true:

- It has **more than 5 active cases** piling up (too many cases stuck there)
- Its **average time exceeds the SLA** (time limit) for that stage

SLA thresholds (you can change these in `config.py`):

| Stage | Time Allowed |
|-------|-------------|
| Lead Assignment | 2 hours |
| Qualification | 8 hours |
| Approval | 24 hours |
| Closure | 48 hours |

---
