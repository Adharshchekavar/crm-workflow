## CRM 

## Project Description

This project is a backend API built using Python (Flask) and MySQL.
It is used to store workflow case data and generate analytics for an Operations Manager Dashboard**.

In a CRM system, cases move through different stages such as:

* Lead Assignment
* Qualification
* Approval
* Closure

Managers need to understand:

* How many cases are in each stage
* How many cases are still active
* Which stage is slow (bottleneck)

This project provides APIs that store workflow data and calculate these metrics.



## Technologies Used

* Python
* Flask
* MySQL



## Project Structure

```
project/
│
├── app.py
├── config.py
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



## Setup Instructions

### 1 Install Python

Make sure Python is installed.


### 2 Install Required Libraries

```
pip install flask
pip install mysql-connector-python
```



### 3 Setup MySQL

Open MySQL and update the database settings in config.py

Example:

```
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "1234"
MYSQL_DB = "crm_workflow"
```

The database and table will be created automatically when the application starts.



### 4 Run the Application

Run the server using:

```
python app.py
```

Server will start at:

```
http://127.0.0.1:5000
```

---

## API Endpoints

### 1 Create Workflow Case

POST `/api/cases`

Example Request Body:

```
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


### 2 Stage Metrics

GET `/api/metrics/stages`

This API returns:

* total cases per stage
* active cases per stage



### 3 Bottleneck Detection

GET `/api/metrics/bottlenecks`

This API detects stages where too many cases are active or where processing time exceeds the threshold.



### 4 Workflow Summary

GET `/api/metrics/summary`

This API returns overall workflow statistics such as:

* total active cases
* average workflow completion time
* SLA breaches


## Bottleneck Logic

A stage is considered a bottleneck if:

* Active cases are greater than the threshold
* Stage processing time exceeds SLA limit

These values are defined in config.py.


## API Testing

The APIs can be tested using:

* Postman

