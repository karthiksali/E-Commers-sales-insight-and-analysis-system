# Real-World Sales Analytics System - Django Version

## What this project does
This project allows an admin/user to enter sales transaction data and automatically analyse it in a dashboard.

## Main features
- Admin login template
- Django admin panel for managing sales data
- Sales entry form using HTML, CSS and Django forms
- SQLite database storage
- Dashboard with total sales, total orders, total quantity and average order value
- Category-wise sales analysis
- Product-wise sales analysis
- City-wise sales analysis
- Payment-wise sales analysis
- Recent sales table
- Edit and delete sales records
- JavaScript chart visualisation using Chart.js

## Converted from the previous project
The previous code was based on Next.js, TypeScript and static JSON. For a real-world project, that structure was not enough because the user could not properly enter, store, update and analyse sales data in a database.

## Removed unwanted parts
- Node.js build folders such as `.next`
- TypeScript configuration files
- Demo API routes
- Static JSON-only dashboard dependency
- Unnecessary frontend package dependencies
- Recharts dependency
- Generated cache files

## Replacement technologies
- Backend: Python Django
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- Charts: Chart.js
- Admin: Django Admin + custom login template

## How to run
```bash
cd ecommerce_sales_realworld
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_sales
python manage.py runserver
```

## Pages
- Login: http://127.0.0.1:8000/accounts/login/
- Dashboard: http://127.0.0.1:8000/
- Enter Sales Data: http://127.0.0.1:8000/sales/add/
- All Sales Records: http://127.0.0.1:8000/sales/
- Admin Panel: http://127.0.0.1:8000/admin/

## Sales fields analysed
- Order ID
- Sale date
- Customer name
- City and state
- Category
- Product name
- Quantity
- Unit price
- Discount
- Payment mode
- Net sales amount
