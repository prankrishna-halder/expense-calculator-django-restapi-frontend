# Expense Calculator

A full-stack expense tracking application built with Django REST Framework and vanilla JavaScript.

## Features

- 💰 Add, view, and delete expenses
- 📊 Real-time statistics (total expenses, total amount)
- 🎨 Modern, responsive UI with gradient design
- 🔄 RESTful API with Django REST Framework
- 📱 Mobile-friendly interface

## Tech Stack

- **Backend**: Django 5.2.8, Django REST Framework
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: SQLite (development)
- **API**: RESTful API with CRUD operations

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd expense_calculator
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install django djangorestframework django-cors-headers
```

4. Run migrations:
```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

5. Create a superuser (optional):
```bash
python3 manage.py createsuperuser
```

6. Run the development server:
```bash
python3 manage.py runserver
```

7. Open your browser and navigate to:
   - Frontend: `http://127.0.0.1:8000/`
   - API: `http://127.0.0.1:8000/api/`
   - Admin: `http://127.0.0.1:8000/admin/`

## API Endpoints

- `GET /api/expenses/` - List all expenses
- `POST /api/expenses/` - Create a new expense
- `GET /api/expenses/{id}/` - Retrieve a specific expense
- `PUT /api/expenses/{id}/` - Update a specific expense
- `DELETE /api/expenses/{id}/` - Delete a specific expense

## Project Structure

```
expense_calculator/
├── expense_calculator/     # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── expenses/              # Main app
│   ├── models.py         # Expense model
│   ├── serializers.py    # API serializers
│   ├── views.py          # API views
│   ├── admin.py          # Admin configuration
│   └── templates/        # Frontend templates
│       └── expenses/
│           └── index.html
├── manage.py
└── db.sqlite3
```

## Model Schema

**Expense Model:**
- `name`: CharField - Name of the expense
- `amount`: DecimalField - Amount spent
- `timestamp`: DateTimeField - Auto-generated timestamp
- `category`: CharField - Expense category

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
