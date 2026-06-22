# Building Intelligence Platform

An AI-powered platform for smart building analytics, anomaly detection, predictive maintenance, and operational intelligence.

## Vision

Transform raw building sensor data into actionable insights using Machine Learning and Artificial Intelligence.

---

# Requirements

## Functional Requirements

### FR-001 Data Ingestion

The platform shall ingest data from multiple sources:

- BACnet
- Modbus RTU/TCP
- MQTT
- REST API
- CSV Upload

Supported sensor types:

- Temperature
- Humidity
- CO₂
- Energy Consumption
- Occupancy
- Alarms
- Equipment Status

---

### FR-002 Time-Series Storage

The platform shall store historical and real-time sensor data.

Suggested storage:

- InfluxDB

Data retention should support long-term analysis and model training.

---

### FR-003 Asset Management

The platform shall maintain asset metadata.

Example assets:

- AHU
- FCU
- Chiller
- Energy Meter
- Air Quality Sensor

Asset information includes:

- Asset ID
- Asset Type
- Location
- Building
- Floor

---

### FR-004 Data Quality Monitoring

The platform shall detect:

- Missing values
- Duplicate records
- Sensor freeze conditions
- Out-of-range values
- Communication failures

---

### FR-005 Feature Engineering

The platform shall automatically generate features for machine learning.

Examples:

- Hour of day
- Day of week
- Weekend flag
- Rolling average
- Rolling standard deviation
- Temperature delta
- Energy consumption trend

---

### FR-006 Anomaly Detection

The platform shall identify abnormal equipment behavior.

Examples:

- Abnormal energy consumption
- Temperature deviation
- Sensor malfunction
- Equipment operating outside expected conditions

Initial algorithms:

- Isolation Forest
- Local Outlier Factor
- One-Class SVM

---

### FR-007 Energy Forecasting

The platform shall forecast future energy consumption in a post-MVP release.

Energy forecasting is intentionally separated from the MVP because it requires more
historical data, model evaluation, and operational validation than initial anomaly
detection.

Forecast horizons:

- 1 hour
- 24 hours
- 7 days

Outputs:

- Predicted energy consumption
- Confidence score

---

### FR-008 Root Cause Analysis

The platform shall identify probable causes of abnormal events in a post-MVP release.

Initial root cause analysis should use a rule engine and correlation analysis before
introducing AI-driven diagnosis.

Examples:

- Dirty filters
- Incorrect setpoints
- High occupancy
- Sensor failure
- Equipment degradation

Example rule:

```python
if filter_pressure > threshold:
    root_cause = "Dirty Filter"
```

---

### FR-009 Alert Management

The platform shall generate alerts with severity levels.

Severity:

- Info
- Warning
- Critical

Alerts should include:

- Asset ID
- Event description
- Timestamp
- Recommended action

---

### FR-010 Recommendation Engine

The platform shall generate actionable recommendations.

Examples:

- Increase setpoint
- Inspect filter
- Schedule maintenance
- Investigate sensor calibration

---

### FR-011 AI Copilot

The platform shall support natural language interaction.

Example questions:

- Why is AHU-03 consuming more energy today?
- Show anomalies from the last 24 hours.
- Which equipment requires maintenance?

The platform shall provide data-driven explanations.

---

## Non-Functional Requirements

### NFR-001 Scalability

Support:

- 1,000+ devices
- Millions of time-series records

---

### NFR-002 Performance

Target latency:

- Data ingestion < 5 seconds
- Prediction response < 3 seconds

---

### NFR-003 Reliability

Target availability:

- 99% uptime

---

### NFR-004 Security

Support:

- JWT Authentication
- Role-Based Access Control (RBAC)
- API Authorization

---

## Machine Learning Requirements

### ML-001 Model Training

Initial algorithms:

- Random Forest
- Gradient Boosting
- XGBoost
- Isolation Forest

---

### ML-002 Model Evaluation

Regression metrics:

- MAE
- RMSE
- R² Score

Classification metrics:

- Precision
- Recall
- F1 Score

Anomaly Detection metrics:

- ROC-AUC
- Precision@K

---

### ML-003 Model Management

Track:

- Model version
- Training date
- Dataset version
- Performance metrics

---

## API Requirements

### Data Ingestion

```http
POST /api/v1/ingest
```

### Energy Prediction

```http
POST /api/v1/predict-energy
```

### Anomaly Detection

```http
POST /api/v1/detect-anomaly
```

### Root Cause Analysis

```http
POST /api/v1/root-cause
```

### AI Copilot

```http
POST /api/v1/copilot
```

---

## MVP Scope

The first version should include:

- Data Ingestion
- InfluxDB Integration
- Data Quality Validation
- Feature Engineering
- Anomaly Detection
- FastAPI Backend
- Grafana Dashboard

---

## Release Plan

### Phase 1 (MVP)

- Data Ingestion
- InfluxDB
- Feature Engineering
- Data Quality
- Anomaly Detection
- Dashboard

### Phase 2

- Energy Forecasting

### Phase 3

- Root Cause Analysis

### Phase 4

- AI Copilot
- Recommendation Engine
- Digital Twin Integration

---

## Architecture

```mermaid
flowchart TD
    A[Sensors]
    B[Ingestion API]
    C[InfluxDB]
    D[Feature Engineering]
    E[Anomaly Detection]
    F[Forecasting]
    G[FastAPI]
    H[Grafana]
    I[AI Copilot]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    G --> H
    G --> I
```

---

## Success Metrics

### Data Quality

- Missing data rate < 5%
- Duplicate records < 1%

### Anomaly Detection

- Precision > 80%
- Recall > 80%

### API

- P95 response time < 3s

### Platform

- Support 1000+ devices

---

## Technology Stack

### Backend

- Python
- FastAPI

### Machine Learning

- scikit-learn
- Pandas
- NumPy

### Database

- InfluxDB
- PostgreSQL

### Visualization

- Grafana

### Infrastructure

- Docker
- AWS ECS
- GitHub Actions

---

## Development Setup

### Prerequisites

- Python 3.11 or newer
- Docker Desktop, if running the full local stack
- `make`

### 1. Create Local Environment File

```bash
cp .env.example .env
```

Edit `.env` and replace every placeholder value with local development values.

Notes:

- `.env` is ignored by Git and should contain real local parameters.
- `.env.example` is committed and should only contain placeholders.
- For Docker, make sure `API_PORT`, `API_PUBLIC_PORT`, `INFLUXDB_PORT`, `POSTGRES_PORT`, and `GRAFANA_PORT` are valid port numbers.
- For local Postgres, prefer a non-default host port such as `15432` to avoid conflicts with other local database tools.
- For the FastAPI app, `API_V1_PREFIX` must start with `/`, for example `/api/v1`.

### 2. Run Local Python API

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
make dev
```

The API will be available at:

- Health check: `GET http://localhost:8000/health`
- API docs: `http://localhost:8000/docs`

Stop the API with `Ctrl+C`.

If the reload watcher fails on macOS or in a restricted shell, run:

```bash
make dev-basic
```

### 3. Run Docker Stack

```bash
make compose-up
```

Local services:

- FastAPI: `http://localhost:8000`
- InfluxDB: `http://localhost:8086`
- Grafana: `http://localhost:3000`
- PostgreSQL: `localhost:<POSTGRES_PORT>`

PostgreSQL is not an HTTP service, so do not open `localhost:<POSTGRES_PORT>` in a browser.
Use the database commands instead:

```bash
make db-check
make db-shell
```

If Postgres was initialized with old local settings and you need a clean database,
reset the Docker volumes:

```bash
make db-reset
```

This removes local Docker volumes for the stack and starts Postgres again.

Stop the Docker stack with:

```bash
make compose-down
```

### 4. Run Quality Checks

```bash
make test
make lint
```

### 5. Verify API Endpoints

After starting the API, verify the health endpoint:

```bash
curl http://localhost:8000/health
```

Expected response shape:

```json
{
  "status": "ok",
  "environment": "<environment-name>"
}
```

Open the interactive API documentation:

```text
http://localhost:8000/docs
```

Useful MVP endpoints:

- `POST /api/v1/ingest`
- `POST /api/v1/predict-energy`
- `POST /api/v1/detect-anomaly`
- `POST /api/v1/root-cause`
- `POST /api/v1/copilot`

## Current Source Layout

```text
src/building_intelligence/
  api/v1/routes/       FastAPI endpoint modules
  core/                Application configuration and shared dependencies
  ml/
    anomaly/           Anomaly detection model code
    forecasting/       Energy forecasting model code
    training/          Model training pipelines
    inference/         Shared inference interfaces
  repositories/        InfluxDB and PostgreSQL data access adapters
  models/              Pydantic request and response schemas
  services/            Ingestion, data quality, ML, and copilot service logic
  utils/               Shared utility helpers
infra/grafana/         Local Grafana provisioning
tests/                 API smoke tests
```
