<div align="center">

  # 📦 Full-Stack Product Inventory Management System (Inventory-CRUD)

  [![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
  [![FastAPI Framework](https://img.shields.io/badge/framework-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)
  [![PostgreSQL Database](https://img.shields.io/badge/database-PostgreSQL-336791.svg)](https://www.postgresql.org/)
  [![React UI](https://img.shields.io/badge/frontend-React%2018-61DAFB.svg)](https://react.dev/)
  [![SQLAlchemy ORM](https://img.shields.io/badge/ORM-SQLAlchemy-red.svg)](https://www.sqlalchemy.org/)
  [![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

  ---

  **A modern, production-ready product inventory management system with a high-performance FastAPI REST API, PostgreSQL database persistence, and an interactive React frontend.**

  *Seamlessly manage, search, filter, and track product inventory with real-time feedback, column sorting, dynamic forms, and automated database initialization.*
</div>

---

## 📖 Table of Contents
- [🔍 System Architecture](#-system-architecture)
- [✨ Key Features](#-key-features)
  - [1. FastAPI REST Backend](#1-fastapi-rest-backend)
  - [2. Interactive React Frontend](#2-interactive-react-frontend)
- [📂 Project Structure](#-project-structure)
- [🛠️ Installation & Configuration](#%EF%B8%8F-installation--configuration)
  - [Prerequisites](#prerequisites)
  - [Database Setup](#1-database-setup)
  - [Backend Setup (FastAPI)](#2-backend-setup-fastapi)
  - [Frontend Setup (React)](#3-frontend-setup-react)
- [🚀 Running the Application](#-running-the-application)
- [🔌 API Endpoint Specifications](#-api-endpoint-specifications)
- [🛡️ Technologies & Libraries](#-technologies--libraries)
- [📝 License](#-license)

---

## 🔍 System Architecture

```mermaid
graph TD
    User(["User / Admin"]) -->|"Interacts with UI"| ReactApp["React 18 Frontend"]
    ReactApp -->|"HTTP / REST API Calls via Axios"| FastAPI["FastAPI Backend Server"]
    
    subgraph BackendDataPipeline ["FastAPI Backend & Data Pipeline"]
        FastAPI -->|"Request Validation"| Pydantic["Pydantic Models"]
        FastAPI -->|"Dependency Injection"| DBSession["SQLAlchemy Session Engine"]
        DBSession -->|"Auto Schema Creation & Seeding"| SeedCheck{"Table Empty?"}
        SeedCheck -->|"Yes"| SeedData["Insert Initial Products"]
        SeedCheck -->|"No"| ORM["SQLAlchemy ORM Operations"]
        SeedData --> ORM
        ORM -->|"SQL Queries"| PostgresDB[("PostgreSQL Database")]
    end
    
    subgraph FrontendFeatures ["Frontend Features & UI State"]
        ReactApp --> SearchFilter["Real-time Search & Filter Engine"]
        ReactApp --> SortingEngine["Multi-Column Table Sorting"]
        ReactApp --> AutoDismiss["5-sec Auto-Dismiss Alert Banners"]
        ReactApp --> ModalForm["Inline Product Create / Edit Modal"]
    end
```

---

## ✨ Key Features

### 1. FastAPI REST Backend
* **Complete CRUD Operations**: Implements standard HTTP verbs (`GET`, `POST`, `PUT`, `DELETE`) for managing products.
* **PostgreSQL Persistence**: Replaced temporary in-memory stores with SQLAlchemy ORM mapped directly to a local or remote PostgreSQL database instance.
* **Automated Seeding & Table Creation**: Automatically creates database tables on boot (`Base.metadata.create_all`) and seeds initial sample products if the database table is empty.
* **Strict Type & Schema Validation**: Enforces robust request/response validation using **Pydantic** (`Products` model).
* **CORS Middleware Integration**: Enabled cross-origin resource sharing specifically configured for local development (`http://localhost:3000`).
* **Interactive Documentation**: Out-of-the-box API exploration via **Swagger UI** (`/docs`) and **ReDoc** (`/redoc`).

### 2. Interactive React Frontend
* **Modern Glassmorphism UI**: High-contrast, clean dark/light UI with smooth gradient headers and hover micro-animations.
* **Real-Time Live Search**: Instantly filters products by matching name or description as the user types.
* **Dynamic Column Sorting**: Supports ascending/descending sorting across Product ID, Name, Price, and Quantity.
* **In-Line Product Management**: Dedicated modals and inline forms for adding new items or updating existing details.
* **Auto-Dismissing Alerts**: Displays success and error feedback banners that automatically fade out after 5 seconds.
* **Axios Integration**: Clean HTTP client integration with a proxy target set to `http://localhost:8000`.

---

## 📂 Project Structure

```text
Inventory-CRUD/
├── main.py               # FastAPI application entrypoint & API endpoints
├── database.py           # Database engine & sessionmaker setup
├── database_models.py    # SQLAlchemy ORM database table definitions
├── models.py             # Pydantic data validation schemas
├── .gitignore            # Git exclusion rules
├── README.md             # Project documentation
└── frontend/             # React single-page application
    ├── public/           # Static assets & HTML template
    │   └── index.html
    ├── package.json      # Frontend dependencies & scripts
    └── src/
        ├── App.js        # Main React dashboard & CRUD logic
        ├── App.css       # Main app layout, modal, & table styling
        ├── TaglineSection.js # Header branding banner component
        ├── TaglineSection.css# Header banner visual styling
        ├── index.js      # React application entrypoint
        └── index.css     # Global CSS rules & reset
```

---

## 🛠️ Installation & Configuration

### Prerequisites
Before running the application, ensure you have installed:
- **Python 3.10+** (with `pip` and `venv`)
- **Node.js 16+** & **npm**
- **PostgreSQL Server 14+**

---

### 1. Database Setup
1. Ensure your PostgreSQL service is running locally on default port `5432`.
2. Create a PostgreSQL database named `kamalesh` (or update `database.py`):
   ```sql
   CREATE DATABASE kamalesh;
   ```
3. Update database credentials in `database.py`:
   ```python
   db_url = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/kamalesh"
   ```

---

### 2. Backend Setup (FastAPI)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Kamalesh122005/Inventory-CRUD.git
   cd Inventory-CRUD
   ```

2. **Create and activate a virtual environment:**
   - **macOS / Linux:**
     ```bash
     python3 -m venv myenv
     source myenv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```powershell
     python -m venv myenv
     myenv\Scripts\activate.ps1
     ```

3. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
   ```

---

### 3. Frontend Setup (React)

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install node dependencies:**
   ```bash
   npm install
   ```

---

## 🚀 Running the Application

### Step 1: Launch FastAPI Backend
From the project root directory (with virtual environment activated):
```bash
uvicorn main:app --reload
```
- **Backend API**: `http://localhost:8000`
- **Swagger Documentation**: `http://localhost:8000/docs`
- **ReDoc Documentation**: `http://localhost:8000/redoc`

### Step 2: Launch React Frontend
In a new terminal tab, navigate to `frontend/`:
```bash
cd frontend
npm start
```
- **React Dashboard**: `http://localhost:3000`

---

## 🔌 API Endpoint Specifications

| HTTP Method | Endpoint | Description | Query / Path Params |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Root health check & welcome message | None |
| `GET` | `/products` | Fetch list of all inventory products | None |
| `GET` | `/products/{id}` | Fetch a single product by ID | `id` (int, path) |
| `POST` | `/create-products` | Create a new product entry | None (JSON Body) |
| `PUT` | `/update-products` | Update existing product details | `id` (int, query) + JSON Body |
| `DELETE` | `/delete-products/{id}` | Remove a product from inventory | `id` (int, path) |

---

### Sample Request Payloads

#### Create Product (`POST /create-products`)
```json
{
  "id": 5,
  "name": "Mechanical Keyboard",
  "description": "RGB mechanical keyboard with tactile brown switches",
  "price": 89.99,
  "quantity": 25
}
```

#### Update Product (`PUT /update-products?id=5`)
```json
{
  "id": 5,
  "name": "Wireless Mechanical Keyboard",
  "description": "Dual-mode Bluetooth/2.4G RGB mechanical keyboard",
  "price": 99.99,
  "quantity": 30
}
```

---

## 🛡️ Technologies & Libraries

| Category | Component / Tool | Usage |
| :--- | :--- | :--- |
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) | High-performance Python web framework for building APIs |
| **ASGI Server** | [Uvicorn](https://www.uvicorn.org/) | Lightning-fast ASGI server implementation |
| **Database** | [PostgreSQL](https://www.postgresql.org/) | Relational database management system |
| **ORM** | [SQLAlchemy](https://www.sqlalchemy.org/) | Python SQL Toolkit and Object Relational Mapper |
| **Data Validation** | [Pydantic](https://docs.pydantic.dev/) | Data parsing and schema validation using Python type hints |
| **Database Driver** | [psycopg2-binary](https://psycopg.org/) | PostgreSQL database adapter for Python |
| **Frontend UI** | [React 18](https://react.dev/) | JavaScript library for building user interfaces |
| **HTTP Client** | [Axios](https://axios-http.com/) | Promise-based HTTP client for the browser and node.js |

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.