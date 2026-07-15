# Retail Customer Orders Application

## Overview

This project is a simple retail customer and order management application built with a React frontend and a Python FastAPI backend.

The application provides a user interface for managing customers and consuming REST APIs exposed by the backend service.

The current focus is customer management, with future enhancements planned around order management, product analytics, and dashboard reporting.

---

# Architecture

The solution consists of two main components:

```
Retail Customer Orders
│
├── Frontend
│   └── React + TypeScript + Vite
│
└── Backend
    └── Python FastAPI + PostgreSQL
```

---

# Backend API

## Technologies Used

- Python 3
- FastAPI
- SQLAlchemy ORM
- PostgreSQL
- Pydantic models
- Uvicorn web server
- Pytest for automated testing
- Swagger / OpenAPI documentation

---

## Implemented API Features

### Customer Management

The following customer endpoints have been implemented:

| Endpoint | Description |
|---|---|
| GET /customers | Retrieve customers with paging and search |
| GET /customers/{id} | Retrieve customer details |
| POST /customers | Create a customer |
| PUT /customers/{id} | Update customer |
| DELETE /customers/{id} | Delete customer |
| GET /customers/{id}/orders | Retrieve customer orders |

---

## API Features To Be Implemented

The following backend functionality is planned:

### 1. Orders

Add order management functionality.

Planned features:

- Create orders
- Retrieve orders
- Update order status
- Delete orders
- Retrieve customer order history
- Calculate order totals

---

### 2. Categories

Add category management.

Planned features:

- Create categories
- Update categories
- Delete categories
- Retrieve products by category

---

### 3. Dashboard API

Create dashboard reporting endpoints.

Planned metrics:

- Total customers
- Total orders
- Total sales
- Average order value
- Sales trends

---

### 4. Top Spenders

Add reporting endpoints to identify highest spending customers.

Example:

```
GET /dashboard/top-spenders
```

Returns:

- Customer name
- Number of orders
- Total amount spent

---

### 5. Top Products

Add product performance reporting.

Example:

```
GET /dashboard/top-products
```

Returns:

- Product name
- Quantity sold
- Revenue generated

---

### 6. Category Sales

Add sales analysis by category.

Example:

```
GET /dashboard/category-sales
```

Returns:

- Category name
- Number of products sold
- Total revenue

---

# Frontend UI

## Technologies Used

- React
- TypeScript
- Vite
- Bootstrap
- Axios
- TanStack React Query
- Zustand (state management)
- React Router
- Bootstrap Icons

---

# Implemented UI Features

## Customer List

The customer management screen currently supports:

- Display customer list
- Pagination
- Customer search
- View customer details
- Edit customer
- Delete customer
- Toast notifications
- API integration using Axios
- Server state management using React Query

---

## Customer Edit

Implemented functionality:

- Edit customer information
- Form validation
- Update customer through API
- Refresh customer list after update

---

## Customer Delete

Implemented functionality:

- Delete customer
- Confirmation modal
- Success/error notifications
- Automatic refresh after deletion

---

## Simple Dashboard

A basic dashboard layout has been created.

Current dashboard areas:

- Customer summary
- Application navigation
- Placeholder sections for future reporting

---

# Frontend Features To Be Implemented

## 1. Orders UI

Add order management screens.

Planned features:

- View orders
- Create order
- Edit order
- Delete order
- View customer order history
- Order status management

---

## 2. Categories UI

Add category management.

Planned features:

- Category list
- Create category
- Edit category
- Delete category
- Product filtering by category

---

## 3. Dashboard Improvements

Enhance dashboard with real data from the API.

Planned widgets:

- Total customers
- Total orders
- Total sales
- Average order value
- Sales charts

---

## 4. Top Spenders

Add dashboard component showing:

- Highest spending customers
- Total customer spend
- Order count

---

## 5. Top Products

Add dashboard component showing:

- Best selling products
- Units sold
- Revenue generated

---

## 6. Category Sales

Add dashboard visualisations showing:

- Sales by category
- Category revenue comparison
- Product performance by category

---

# Running the Application

## Backend API

Install dependencies:

```bash
pip install -r requirements.txt
```

Run API:

```bash
uvicorn app.main:app --reload
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Frontend UI

Install dependencies:

```bash
npm install
```

Run development server:

```bash
npm run dev
```

The application will start using the Vite development server.

---

# Project Status

## Completed

✅ FastAPI backend structure  
✅ PostgreSQL database integration  
✅ Customer CRUD API  
✅ Customer search and pagination  
✅ React customer management UI  
✅ Edit customer functionality  
✅ Delete customer functionality  
✅ React Query API integration  
✅ Zustand setup for frontend state management  
✅ Basic dashboard layout  

---

## Future Enhancements

⬜ Order management  
⬜ Category management  
⬜ Product management  
⬜ Dashboard analytics  
⬜ Sales reporting  
⬜ Top spender reports  
⬜ Top product reports  
⬜ Category sales reports  

---

# Purpose

This project demonstrates building a full-stack retail application using modern frontend and backend technologies.

It showcases:

- REST API development
- Database integration
- Frontend state management
- Component-based UI development
- API communication
- CRUD operations
- Reporting and analytics capabilities