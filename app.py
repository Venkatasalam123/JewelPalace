from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Product, CartItem, WishlistItem, Order, OrderItem, Testimonial
from config import Config
from datetime import datetime
import os

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Create instance directory if it doesn't exist
os.makedirs('instance', exist_ok=True)

# Create database tables
with app.app_context():
    db.create_all()

# Metal prices (can be updated dynamically)
METAL_PRICES = {
    'gold_1g': 5537,
    'gold_8g': 43296,
    'silver_1g': 500,
    'gold_coin': 5637
}

@app.context_processor
def inject_metal_prices():
    """Make metal prices available to all templates"""
    return dict(metal_prices=METAL_PRICES)

@app.template_filter('product_image')
def product_image_filter(image_url, product, size='300x300'):
    """
    Filter to handle product images - supports local files and online URLs
    If image_url is provided (local filename or full URL), use it
    Otherwise, fetch from online sources based on product category
    
    Args:
        image_url: The image URL from product.image_url (can be None, local filename, or online URL)
        product: Product object with category attribute
        size: Image size (default: '300x300')
    """
    from flask import url_for
    
    # Handle None, empty string, or string "None"
    if image_url is None or image_url == '' or str(image_url).strip().lower() == 'none':
        image_url = None
    else:
        image_url_str = str(image_url).strip()
        # If a valid online URL is provided, use it
        if image_url_str.startswith('http://') or image_url_str.startswith('https://'):
            return image_url_str
        # If it's a local filename, use it
        if image_url_str:
            # Local image in static/images/products/ folder
            return url_for('static', filename=f'images/products/{image_url_str}')
    
    # If no image_url provided, fetch from online based on category
    # Handle product object
    if hasattr(product, 'category'):
        product_category = product.category
    else:
        product_category = None
    
    # Map categories to search keywords for jewelry images
    category_keywords = {
        'Gold': 'gold+jewelry',
        'Silver': 'silver+jewelry',
        '92.5 Silver': 'silver+jewelry',
        'Gold Polish Silver': 'gold+jewelry'
    }
    
    # Get keyword based on category
    keyword = 'jewelry'  # Default
    if product_category and product_category in category_keywords:
        keyword = category_keywords[product_category]
    
    # Use Unsplash Source API as fallback
    try:
        width, height = size.split('x')
    except:
        width, height = '300', '300'
    
    return f'https://source.unsplash.com/{width}x{height}/?{keyword}'

@app.route('/')
def index():
    """Homepage with all sections"""
    # Get new arrivals - prioritize products with newarrival images
    new_arrivals = Product.query.filter(
        Product.image_url.like('%newarrival%')
    ).limit(4).all()
    
    # If we don't have 4 new arrival products, fill with most recent products
    if len(new_arrivals) < 4:
        remaining = 4 - len(new_arrivals)
        if new_arrivals:
            existing_ids = [p.id for p in new_arrivals]
            additional = Product.query.filter(
                ~Product.id.in_(existing_ids)
            ).order_by(Product.created_at.desc()).limit(remaining).all()
        else:
            # If no newarrival products found, just get first 4 products
            additional = Product.query.order_by(Product.id.asc()).limit(4).all()
        new_arrivals.extend(additional)
        new_arrivals = new_arrivals[:4]  # Ensure we only have 4
    
    testimonials = Testimonial.query.all()
    return render_template('index.html', 
                         new_arrivals=new_arrivals,
                         testimonials=testimonials,
                         metal_prices=METAL_PRICES)

@app.route('/products')
def products():
    """Product listing page with category filters"""
    category = request.args.get('category', '')
    page = request.args.get('page', 1, type=int)
    per_page = 12
    
    query = Product.query
    if category:
        query = query.filter_by(category=category)
    
    products = query.paginate(page=page, per_page=per_page, error_out=False)
    categories = db.session.query(Product.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    return render_template('products.html', 
                         products=products,
                         categories=categories,
                         current_category=category)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Individual product detail page"""
    product = Product.query.get_or_404(product_id)
    related_products = Product.query.filter(
        Product.category == product.category,
        Product.id != product.id
    ).limit(4).all()
    return render_template('product_detail.html', 
                         product=product,
                         related_products=related_products)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    """Add product to cart"""
    product = Product.query.get_or_404(product_id)
    quantity = int(request.form.get('quantity', 1))
    
    # Check if item already in cart
    cart_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=product_id,
            quantity=quantity
        )
        db.session.add(cart_item)
    
    db.session.commit()
    flash('Product added to cart!', 'success')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True, 'message': 'Product added to cart!'})
    
    return redirect(request.referrer or url_for('products'))

@app.route('/remove_from_cart/<int:cart_item_id>', methods=['POST'])
@login_required
def remove_from_cart(cart_item_id):
    """Remove item from cart"""
    cart_item = CartItem.query.get_or_404(cart_item_id)
    if cart_item.user_id != current_user.id:
        flash('Unauthorized action', 'error')
        return redirect(url_for('cart'))
    
    db.session.delete(cart_item)
    db.session.commit()
    flash('Item removed from cart', 'success')
    return redirect(url_for('cart'))

@app.route('/update_cart/<int:cart_item_id>', methods=['POST'])
@login_required
def update_cart(cart_item_id):
    """Update cart item quantity"""
    cart_item = CartItem.query.get_or_404(cart_item_id)
    if cart_item.user_id != current_user.id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    quantity = int(request.form.get('quantity', 1))
    if quantity <= 0:
        db.session.delete(cart_item)
    else:
        cart_item.quantity = quantity
    
    db.session.commit()
    return jsonify({'success': True})

@app.route('/cart')
@login_required
def cart():
    """Shopping cart page"""
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/add_to_wishlist/<int:product_id>', methods=['POST'])
@login_required
def add_to_wishlist(product_id):
    """Add product to wishlist"""
    # Check if already in wishlist
    existing = WishlistItem.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    
    if existing:
        flash('Product already in wishlist', 'info')
        return jsonify({'success': False, 'message': 'Already in wishlist'})
    
    wishlist_item = WishlistItem(
        user_id=current_user.id,
        product_id=product_id
    )
    db.session.add(wishlist_item)
    db.session.commit()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True, 'message': 'Added to wishlist!'})
    
    flash('Product added to wishlist!', 'success')
    return redirect(request.referrer or url_for('products'))

@app.route('/remove_from_wishlist/<int:wishlist_item_id>', methods=['POST'])
@login_required
def remove_from_wishlist(wishlist_item_id):
    """Remove item from wishlist"""
    wishlist_item = WishlistItem.query.get_or_404(wishlist_item_id)
    if wishlist_item.user_id != current_user.id:
        flash('Unauthorized action', 'error')
        return redirect(url_for('wishlist'))
    
    db.session.delete(wishlist_item)
    db.session.commit()
    flash('Item removed from wishlist', 'success')
    return redirect(url_for('wishlist'))

@app.route('/wishlist')
@login_required
def wishlist():
    """Wishlist page"""
    wishlist_items = WishlistItem.query.filter_by(user_id=current_user.id).all()
    return render_template('wishlist.html', wishlist_items=wishlist_items)

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        # Create user
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """Checkout page"""
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    if not cart_items:
        flash('Your cart is empty', 'info')
        return redirect(url_for('cart'))
    
    total = sum(item.product.price * item.quantity for item in cart_items)
    
    if request.method == 'POST':
        shipping_address = request.form.get('shipping_address')
        
        # Create order
        order = Order(
            user_id=current_user.id,
            total_amount=total,
            shipping_address=shipping_address,
            status='pending'
        )
        db.session.add(order)
        db.session.flush()
        
        # Create order items
        for cart_item in cart_items:
            order_item = OrderItem(
                order_id=order.id,
                product_id=cart_item.product_id,
                quantity=cart_item.quantity,
                price=cart_item.product.price
            )
            db.session.add(order_item)
        
        # Clear cart
        for cart_item in cart_items:
            db.session.delete(cart_item)
        
        db.session.commit()
        
        flash(f'Order placed successfully! Order ID: {order.id}', 'success')
        return redirect(url_for('index'))
    
    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route('/get_cart_count')
@login_required
def get_cart_count():
    """Get cart item count for AJAX"""
    count = CartItem.query.filter_by(user_id=current_user.id).count()
    return jsonify({'count': count})

@app.route('/get_wishlist_count')
@login_required
def get_wishlist_count():
    """Get wishlist item count for AJAX"""
    count = WishlistItem.query.filter_by(user_id=current_user.id).count()
    return jsonify({'count': count})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

