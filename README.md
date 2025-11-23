# Sri Rajeswari Jewel Palace - E-commerce Website

A Flask-based e-commerce website for a jewelry shop where customers can browse and order products.

## Features

- **Product Browsing**: Browse products by category (Gold, Silver, 92.5 Silver, Gold Polish Silver)
- **Shopping Cart**: Add products to cart and manage quantities
- **Wishlist**: Save favorite products for later
- **User Authentication**: Register and login functionality
- **Order Management**: Place orders (checkout without payment integration)
- **Interactive UI**: 
  - Product hover effects with quick view and add to cart buttons
  - Auto-scrolling testimonials carousel
  - Responsive design for mobile, tablet, and desktop
- **Homepage Sections**:
  - Banner carousel
  - New Arrivals
  - Exclusive Collections
  - Exclusive Designs (Man, Women, Kids, Gifts)
  - Testimonials
  - Service Features
  - Company Values

## Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the database**:
   The database will be created automatically when you run the app for the first time.

3. **Populate sample data**:
   ```bash
   python populate_db.py
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the website**:
   Open your browser and go to `http://localhost:5000`

## Project Structure

```
SRJP Website/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── models.py              # Database models
├── populate_db.py         # Script to add sample data
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── products.html
│   ├── product_detail.html
│   ├── cart.html
│   ├── wishlist.html
│   ├── login.html
│   ├── register.html
│   └── checkout.html
└── static/
    ├── css/
    │   ├── style.css
    │   └── animations.css
    ├── js/
    │   ├── main.js
    │   └── testimonials.js
    └── images/
        └── products/
```

## Usage

1. **Register/Login**: Create an account or login to access cart and wishlist features
2. **Browse Products**: View products on the homepage or products page
3. **View Product Details**: Click on any product to see detailed information
4. **Add to Cart**: Add products to your shopping cart
5. **Manage Wishlist**: Save products to your wishlist
6. **Checkout**: Proceed to checkout to place an order (payment integration not included)

## Technologies Used

- **Backend**: Flask, SQLAlchemy, Flask-Login
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite (can be migrated to PostgreSQL/MySQL for production)

## Notes

- Payment integration is not included (placeholder for future implementation)
- Uses SQLite database by default (suitable for development)
- Sample product images use placeholder URLs - replace with actual product images
- Metal prices are hardcoded but can be made dynamic

## Future Enhancements

- Payment gateway integration (Razorpay/Stripe)
- Admin panel for managing products and orders
- Product search functionality
- Email notifications
- Order tracking
- Product reviews and ratings
- Image upload functionality

