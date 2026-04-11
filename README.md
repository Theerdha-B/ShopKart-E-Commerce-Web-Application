🛒 ShopKart – E-Commerce Web Application

ShopKart is a full-stack E-Commerce Web Application developed using Python and Django.
The project allows users to browse products, manage categories, add items to the cart, and place orders through a simple checkout process.

It is designed with a responsive user interface and includes user authentication, admin management, and database handling using Django ORM.

🚀 Features

- 🔐 User Authentication  
  - User registration, login, and logout using Django authentication system

- 🛍️ Product Management  
  - Display products with image, price, and category  
  - Category-based product listing (Fruits, Vegetables, Dairy)

- 🔍 Product Search & Filtering  
  - Dynamic product search using Django ORM  
  - Category-based filtering  
  - JavaScript-based live search on product pages

- 🛒 Shopping Cart  
  - Add to cart using session management  
  - View cart items with quantity and subtotal  
  - Automatic total price calculation

- ⚡ Buy Now & Checkout  
  - Direct purchase option  
  - Checkout page with order summary

- 💳 Payment System  
  - Simple payment page  
  - Payment confirmation message

- 🧑‍💻 Admin Panel  
  - Manage products, categories, and users through Django Admin

🛠️ Technologies Used

- Backend: Python, Django  
- Frontend: HTML5, CSS3, Bootstrap, JavaScript  
- Database: SQLite  
- Django ORM and Session Management
  
📂 Project Structure

ShopKart/
│
├── static/          # CSS, JavaScript, Images  
├── templates/       # HTML templates  
├── models.py        # Database models  
├── views.py         # Business logic  
├── urls.py          # URL routing  
└── manage.py

▶️ How to Run the Project

1. Clone the repository

   git clone https://github.com/Theerdha-B/ShopKart-E-Commerce-Web-Application.git

2. Go to the project directory

   cd shopkart

3. Install dependencies

   pip install -r requirements.txt

4. Apply database migrations

   python manage.py migrate

5. Run the server

   python manage.py runserver

6. Open in browser

   http://127.0.0.1:8000/

🎯 Key Highlights

- Dynamic product search and filtering  
- Category-based product browsing  
- Cart and checkout system  
- Responsive UI  
- Django MVT architecture  

📌 Future Improvements

- AJAX-based live search  
- Online payment gateway integration  
- User dashboard and order history  
- Product ratings and reviews  

 👩‍💻 Author

Developed by Theerdha.B
Python Full Stack Developer
