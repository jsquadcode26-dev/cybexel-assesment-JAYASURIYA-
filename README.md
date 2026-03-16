# 🛍️ Product Dashboard with Role-Based Access Control

A full-stack web application built with **Django** (backend) and **React** (frontend) featuring product management, shopping cart, and role-based access control. Only one admin user manages products while customers can browse, add to cart, and checkout.

---

## 🎯 Features

### 📸 Screenshots
![login](./screenshots/login.png)
![Admin Dashboard](./screenshots/admin-dashboard.png)
![Admin Products Management](./screenshots/admin-product.png)
![Customer Dashboard](./screenshots/customer-dashboard.png)
![Customer cart](./screenshots/customer-cartpng)
![Customer checkout](./screenshots/customer-Checkout.png)
#### **Admin Dashboard** 👤
- Add/Edit/Delete products
- View all products
- Manage product catalog
- Admin badge in navbar

#### **Customer Dashboard** 🛍️
- Browse all products
- Add to cart functionality
- View cart with totals
- Smooth checkout process

#### **Authentication**
- User registration with email
- Password login
- Google OAuth integration
- Role-based dashboard

### ✅ **Admin Features**
- Add new products with images, title, price, and description
- Edit existing products
- Delete products
- View all products
- No access to cart or checkout
- Only **ONE** admin user allowed system-wide

### ✅ **Customer Features**
- Browse all products
- Add products to cart
- View cart with total price
- Remove items from cart
- Checkout and place orders
- View order history
- Cannot add/edit/delete products

### ✅ **Authentication & Authorization**
- User registration (automatically becomes customer)
- Email & password login
- Google OAuth login (returns JWT tokens)
- Role-based access control (Admin/Customer)
- JWT token-based API authentication
- Token refresh mechanism
- Secure session management

---

## 🛠️ Tech Stack

### **Backend**
- **Django 6.0+** - Web framework
- **Django REST Framework** - API framework
- **Django Allauth** - Social OAuth
- **Django CORS Headers** - Cross-origin requests
- **djangorestframework-simplejwt** - JWT authentication
- **SQLite** - Database

### **Frontend**
- **React 18+** - UI library
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Bootstrap 5** - UI components
- **CSS3** - Styling

---

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+ and npm
- Git
- Virtual Environment (venv)

---

## 🚀 Installation & Setup

### 1. **Clone the Repository**
```bash
git clone https://github.com/yourusername/product-dashboard.git
cd product-dashboard
```

### 2. **Backend Setup**

#### Create Virtual Environment
```bash
cd backend
python3 -m venv ../.venv
source ../.venv/bin/activate  # On Windows: ..\.venv\Scripts\activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Environment Variables
Create `.env` file in `backend/` directory:
```env
DJANGO_SECRET_KEY=django-insecure-9j@9xq!1!j3r$4f2&g8gk1$9s9y^8m3x!7c
DJANGO_DEBUG=True
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
SITE_PROTOCOL=http
SITE_DOMAIN=localhost:8000
```

#### Run Migrations
```bash
python manage.py migrate
```

#### Create Admin User
```bash
python manage.py create_admin
```

**Output:**
```
✅ Admin User Created Successfully!

📧 Email:    admin@productdashboard.com
👤 Username: admin
🔐 Password: FiKeD5ECwhMlBv9A

⚠️  Save these credentials somewhere safe!
```

### 3. **Frontend Setup**

#### Install Dependencies
```bash
cd frontend
npm install
```

#### Create Environment File (optional)
```bash
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env
```

---

## ▶️ Running the Project

### **Start Backend Server**
```bash
cd backend
source ../.venv/bin/activate  # Activate virtual environment
python manage.py runserver 0.0.0.0:8000
```
- Backend runs at: `http://localhost:8000`
- Django Admin: `http://localhost:8000/admin`

### **Start Frontend Server** (in new terminal)
```bash
cd frontend
npm start
```
- Frontend runs at: `http://localhost:3000`

### **Both Servers Running**
```
Frontend:  http://localhost:3000
Backend:   http://localhost:8000
```

---

## 📱 Usage Guide

### **For Admin Users** 👤

#### 1. Login as Admin
```
Email:    admin@productdashboard.com
Password: FiKeD5ECwhMlBv9A
```
- Go to http://localhost:3000/login
- Enter admin credentials
- Navbar shows "👤 Admin" badge

#### 2. Add Products
- Click **"Add Product"** in navbar
- Fill in product details:
  - Title (required)
  - Price (required)
  - Description (optional)
  - Image (required, JPG/PNG/GIF max 5MB)
- Click **"Add Product"** button

#### 3. Manage Products
- **Edit**: Click "✏️ Edit" on any product
- **Delete**: Click "🗑️ Delete" on any product (requires confirmation)
- **View**: All products visible in dashboard

#### 4. Logout
- Click **"Logout"** button in navbar

### **For Customer Users** 🛍️

#### 1. Register Account
- Go to http://localhost:3000/register
- Fill in registration form:
  - Email (required)
  - Username (required)
  - Password (min 8 characters)
  - Confirm password
- Account automatically becomes **customer** role

#### 2. Login
- Use your credentials to login
- Navbar shows "🛍️ Customer" badge

#### 3. Browse & Add to Cart
- View all products on dashboard
- See product details: title, price, description, image
- Click **"Add to Cart"** button to add product

#### 4. Manage Cart
- Click **"Cart"** in navbar to view cart
- See all items with quantities and total price
- Click **"Remove"** to delete item from cart
- Quantity automatically updates when adding same product

#### 5. Checkout
- Open cart with items
- Click **"Checkout"** button
- Order created successfully
- Redirected to confirmation page
- Cart automatically cleared after checkout

#### 6. View Orders
- Orders history available in next update
- Each order shows date, items, and total

#### 7. Logout
- Click **"Logout"** button in navbar

---

## 🔑 Admin Credentials

```
📧 Email:    admin@productdashboard.com
👤 Username: admin
🔐 Password: FiKeD5ECwhMlBv9A
```

**⚠️ Important:** Change this password after first login!

```bash
# To change admin password
cd backend
source ../.venv/bin/activate
python manage.py changepassword admin
```

---

## 🔐 Role-Based Access Control

### **Permission Matrix**

| Feature | Admin | Customer |
|---------|:-----:|:--------:|
| View Products | ✅ | ✅ |
| Add Products | ✅ | ❌ |
| Edit Products | ✅ | ❌ |
| Delete Products | ✅ | ❌ |
| Add to Cart | ❌ | ✅ |
| View Cart | ❌ | ✅ |
| Checkout | ❌ | ✅ |
| View Orders | ❌ | ✅ |

### **Backend Permission Classes**
```python
IsAdminUser      - Only admin users can access
IsCustomerUser   - Only customer users can access  
IsAuthenticatedUser - Any authenticated user
```

---

## 📡 API Endpoints

### **Authentication**
```
POST   /api/register           - Register new user
POST   /api/login              - Login user (returns JWT)
POST   /api/logout             - Logout user (blacklist token)
GET    /api/me                 - Get current user info
GET    /api/get-tokens         - Get JWT after OAuth
GET    /api/oauth-callback     - OAuth callback
```

### **Products** (Protected by Role)
```
GET    /api/products           - Get all products (public)
POST   /api/products           - Create product (admin only)
GET    /api/products/{id}      - Get product details (public)
PUT    /api/products/{id}      - Update product (admin only)
DELETE /api/products/{id}      - Delete product (admin only)
```

### **Cart** (Customer Only)
```
POST   /api/cart/add           - Add item to cart
GET    /api/cart               - Get cart items
DELETE /api/cart/remove        - Remove item from cart
```

### **Orders** (Customer Only)
```
POST   /api/checkout           - Create order
GET    /api/orders             - Get user orders
```

---

## 📂 Project Structure

```
product-dashboard/
│
├── backend/                    # Django API
│   ├── backend/
│   │   ├── settings.py         # Django configuration
│   │   ├── urls.py             # URL routing
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── users/                  # Authentication & Roles
│   │   ├── models.py           # UserProfile (role-based)
│   │   ├── views.py            # Auth endpoints
│   │   ├── serializers.py      # User/Profile serializers
│   │   ├── permissions.py      # Custom permissions
│   │   ├── admin.py            # Django Admin config
│   │   ├── adapter.py          # OAuth adapter
│   │   ├── urls.py
│   │   └── management/
│   │       └── commands/
│   │           └── create_admin.py
│   │
│   ├── products/               # Product Management
│   │   ├── models.py           # Product model
│   │   ├── views.py            # Product views
│   │   ├── serializers.py
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   ├── cart/                   # Shopping Cart
│   │   ├── models.py           # CartItem model
│   │   ├── views.py            # Cart endpoints
│   │   ├── serializers.py
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   ├── orders/                 # Orders & Checkout
│   │   ├── models.py           # Order model
│   │   ├── views.py            # Checkout endpoint
│   │   ├── serializers.py
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   ├── media/                  # Product images
│   │   └── products/
│   │
│   ├── templates/              # OAuth templates
│   ├── .env                    # Environment variables
│   ├── manage.py
│   ├── db.sqlite3              # SQLite database
│   └── requirements.txt
│
├── frontend/                   # React App
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.js       # Navigation (role-aware)
│   │   │   ├── ProductCard.js  # Product card component
│   │   │   └── ProductList.js  # Product grid
│   │   │
│   │   ├── pages/
│   │   │   ├── Login.js        # Login page
│   │   │   ├── Register.js     # Registration
│   │   │   ├── Dashboard.js    # Main dashboard
│   │   │   ├── AddProduct.js   # Admin product form
│   │   │   ├── Cart.js         # Customer cart
│   │   │   ├── OAuthCallback.js
│   │   │   └── CheckoutSuccess.js
│   │   │
│   │   ├── hooks/
│   │   │   ├── useAuth.js      # Authentication state
│   │   │   └── useRole.js      # User role state
│   │   │
│   │   ├── services/
│   │   │   └── api.js          # Axios instance & endpoints
│   │   │
│   │   ├── App.js              # Route definitions
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   │
│   ├── public/
│   ├── .env                    # Frontend config
│   ├── package.json
│   └── README.md
│
├── .gitignore
├── README.md                   # This file
└── GOOGLE_OAUTH_FIX.md         # OAuth documentation
```

---

## 🔄 Authentication Flows

### **Regular Login/Register**
```
1. User → Frontend: Enters credentials
2. Frontend → Backend: POST /api/login
3. Backend → Frontend: Returns JWT tokens + user role
4. Frontend: Stores tokens in localStorage
5. Frontend: Redirects based on role (admin/customer)
```

### **Google OAuth Login**
```
1. User → Frontend: Clicks "Continue with Google"
2. Frontend → Google: Redirects to Google OAuth
3. Google → Backend: Returns auth code
4. Backend: Creates/authenticates user and session
5. Backend → Frontend: Redirects to /oauth-callback
6. Frontend: Calls /api/get-tokens with session
7. Backend: Returns JWT tokens for authenticated user
8. Frontend: Stores tokens and redirects to dashboard
```

---

## 🛡️ Security Features

✅ **Authentication**
- JWT token-based authentication
- Refresh token rotation
- Token blacklisting on logout
- Session-based OAuth authentication

✅ **Authorization**
- Role-based access control
- Permission validation on every request
- Only one admin user allowed
- Admin role cannot be changed via API

✅ **Password Security**
- Passwords hashed using PBKDF2
- Minimum 8 characters required
- Validates against common patterns
- Password strength validation

✅ **CORS & Cross-Origin**
- CORS limited to localhost:3000
- Credentials enabled for cross-origin
- SameSite cookie policy: Lax
- CSRF protection enabled

✅ **Database Security**
- SQLite for development
- SQL injection prevention via ORM
- User input validation
- Secure password hashing

---

## 🐛 Troubleshooting

### **Port Already in Use**
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or use different port
python manage.py runserver 0.0.0.0:8001
```

### **CORS/Connection Errors**
```
Issue: "Access to XMLHttpRequest blocked by CORS policy"
Solution:
- Ensure React runs on http://localhost:3000
- Check CORS_ALLOWED_ORIGINS in backend/settings.py
- Verify withCredentials: true in api.js
```

### **JWT Token Issues**
```
Issue: "Token is invalid or expired"
Solution: 
- Logout and login again
- Clear localStorage and refresh page
- Check token expiration time in settings.py
```

### **Admin User Not Created**
```bash
cd backend
source ../.venv/bin/activate
python manage.py create_admin    # Recreate admin
```

### **Database Errors**
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
python manage.py create_admin

# Or specific app migration
python manage.py migrate users
python manage.py migrate products
```

### **Dependencies Issues**
```bash
# Reinstall requirements
pip install -r requirements.txt --upgrade

# Or for frontend
npm install --legacy-peer-deps
```

---

## 📝 Environment Variables

### **Backend (.env)**
```env
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True|False
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
SITE_PROTOCOL=http|https
SITE_DOMAIN=localhost:8000
```

### **Frontend (.env)**
```env
REACT_APP_API_URL=http://localhost:8000/api
```

---
