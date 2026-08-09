# Inventory Management CRUD Application 📦

A full-stack product inventory management system built with a **FastAPI** backend, **SQLAlchemy ORM**, **PostgreSQL** database, and a modern **React** frontend. This application provides seamless tracking, searching, sorting, and full CRUD (Create, Read, Update, Delete) operations for product inventory.

---

## 🌟 Key Features

### Backend (FastAPI + PostgreSQL)
- **Full CRUD API**: Endpoints for creating, viewing, updating, and deleting inventory items.
- **PostgreSQL Persistence**: Managed using SQLAlchemy ORM with automatic schema creation and initial seeding.
- **Data Validation**: Request payloads validated using Pydantic models.
- **CORS Enabled**: Configured to seamlessly serve request origins from the React frontend.
- **Interactive Documentation**: Auto-generated Swagger UI (`/docs`) and ReDoc (`/redoc`).

### Frontend (React)
- **Modern Responsive UI**: Clean dashboard interface with gradient styling and hover micro-animations.
- **Real-Time Search & Filter**: Search products dynamically by name or description.
- **Column Sorting**: Sort products easily by ID, Name, Price, or Quantity.
- **Interactive Forms**: In-line creation and editing modal/forms for quick product updates.
- **Auto-Dismiss Notifications**: Real-time feedback banners with automatic dismissal after 5 seconds.

---

## 🛠️ Tech Stack

- **Backend**: Python, FastAPI, SQLAlchemy, PostgreSQL, Pydantic, Uvicorn
- **Frontend**: React.js, Axios, HTML5, CSS3
- **Database**: PostgreSQL

---

## 📁 Project Structure

```text
Inventory-CRUD/
├── database.py           # Database engine & session configuration
├── database_models.py    # SQLAlchemy database tables definition
├── models.py             # Pydantic validation schemas
├── main.py               # FastAPI application & route handlers
├── .gitignore            # Git ignore configuration
├── README.md             # Project documentation
└── frontend/             # React Frontend Application
    ├── public/           # Static public assets
    └── src/              # React source code
        ├── App.js        # Main React component (CRUD UI logic)
        ├── App.css       # App layout & component styles
        ├── TaglineSection.js # Header banner component
        ├── TaglineSection.css# Header banner styling
        ├── index.js      # React entry point
        └── index.css     # Global styles
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have the following installed on your system:
- **Python 3.10+**
- **Node.js 16+** & **npm**
- **PostgreSQL** server running locally

---

### 1. Database Setup

1. Make sure PostgreSQL is running.
2. Create a database named `kamalesh` (or update database configuration in `database.py`).
3. Update the database URL in `database.py` if your PostgreSQL username or password differs:
   ```python
   db_url = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/kamalesh"
   ```

---

### 2. Backend Setup (FastAPI)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Kamalesh122005/Inventory-CRUD--.git
   cd Inventory-CRUD--
   ```

2. **Create and activate a Python virtual environment:**
   - **On macOS/Linux:**
     ```bash
     python3 -m venv myenv
     source myenv/bin/activate
     ```
   - **On Windows (PowerShell):**
     ```powershell
     python -m venv myenv
     myenv\Scripts\activate.ps1
     ```

3. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
   ```

4. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

5. The backend will start at: `http://localhost:8000`
   - **Swagger Docs**: `http://localhost:8000/docs`
   - **ReDoc**: `http://localhost:8000/redoc`

---

### 3. Frontend Setup (React)

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install npm packages:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```

4. The frontend will open at: `http://localhost:3000`

---

## 📡 API Endpoints Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Welcome message |
| `GET` | `/products` | Fetch all products |
| `GET` | `/products/{id}` | Fetch a single product by ID |
| `POST` | `/create-products` | Create a new product |
| `PUT` | `/update-products?id={id}` | Update product details by ID |
| `DELETE` | `/delete-products/{id}` | Delete product by ID |

---

### Sample Product Payload (JSON)

```json
{
  "id": 5,
  "name": "Mechanical Keyboard",
  "description": "RGB mechanical keyboard with red switches",
  "price": 89.99,
  "quantity": 25
}
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page or submit a pull request.

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).