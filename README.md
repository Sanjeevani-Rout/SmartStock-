# SmartStock – Smart Inventory & Order Management System

SmartStock is a web-based inventory and order management application developed using Django. It helps businesses manage products, monitor stock levels, process customer orders, and maintain supplier information through a centralized dashboard.

## Features

- **Dashboard:** View total products, active orders, low-stock items, and suppliers.
- **Product Management:** Add, edit, search, and delete products.
- **Stock Management:** Increase or decrease product stock quantities.
- **Order Management:** Create customer orders and track their status.
- **Automatic Stock Updates:** Stock decreases when an order is placed and is restored when an order is cancelled.
- **Supplier Management:** Add, edit, view, and delete supplier details.
- **Low Stock Alerts:** Identify products that need replenishment.
- **Contact Form:** Submit enquiries through the website.
- **WhatsApp Integration:** Access a WhatsApp chat link.
- **Responsive Design:** Supports desktop and mobile screens.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git and GitHub

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Sanjeevani-Rout/SmartStock-.git
   ```

2. Navigate to the project folder:

   ```bash
   cd SmartStock-
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```powershell
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install django python-dotenv
   ```

5. Create a `.env` file in the project root and add:

   ```text
   SECRET_KEY=your_generated_secret_key
   ```

6. Apply migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.

## Project Purpose

This project demonstrates the development of a smart inventory and order management solution using Django and AI-assisted coding practices.

## Author

Developed by Sanjeevani Rout as part of a Vibe Coding Internship project.