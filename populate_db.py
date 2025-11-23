"""
Script to populate the database with sample products and testimonials
Run this script after setting up the Flask app to add sample data
"""

import os
from pathlib import Path
from app import app
from models import db, Product, Testimonial
from datetime import datetime

def populate_database():
    """Add sample products and testimonials to the database"""
    
    # Ensure instance directory exists (using absolute path)
    basedir = Path(__file__).parent.absolute()
    instance_path = basedir / 'instance'
    instance_path.mkdir(exist_ok=True)
    
    with app.app_context():
        # Create database tables if they don't exist
        db.create_all()
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        # Product.query.delete()
        # Testimonial.query.delete()
        
        # Sample Products
        # Using local images from static/images/products/ folder
        products = [
            # 92.5 Silver Products (New Arrivals)
            Product(
                name="92.5 Necklace Combo Set",
                description="Beautiful silver necklace combo set with intricate design. Perfect for special occasions.",
                price=2500.00,
                category="92.5 Silver",
                image_url="newarrival1.jpeg",  # New arrival image
                stock=15
            ),
            Product(
                name="92.5 Silver Necklace Combo Set",
                description="Elegant silver necklace with butterfly charms. Delicate and charming design.",
                price=2800.00,
                category="92.5 Silver",
                image_url="newarrival2.jpg",  # New arrival image
                stock=12
            ),
            Product(
                name="92.5 silver Earrings",
                description="Stylish rose gold-toned earrings with double-ring design. Modern and elegant.",
                price=1200.00,
                category="92.5 Silver",
                image_url="newarrival3.jpeg",  # New arrival image
                stock=20
            ),
            Product(
                name="92.5 Silver Stud",
                description="Classic pearl-like silver stud earrings. Simple and elegant for everyday wear.",
                price=800.00,
                category="92.5 Silver",
                image_url="newarrival4.jpeg",  # New arrival image
                stock=25
            ),
            # Gold Products
            Product(
                name="Traditional Gold Necklace",
                description="Exquisite traditional gold necklace with intricate temple jewelry design. Perfect for weddings and festivals.",
                price=45000.00,
                category="Gold",
                image_url="exclusive collection 3.png",  # Using local image
                stock=5
            ),
            Product(
                name="Gold Bangle Set",
                description="Set of traditional gold bangles with antique finish. Timeless elegance.",
                price=35000.00,
                category="Gold",
                image_url="women1.jpeg",  # Using local image
                stock=8
            ),
            Product(
                name="Gold Ring with Diamond",
                description="Beautiful gold ring with diamond setting. Perfect for engagement or special occasions.",
                price=25000.00,
                category="Gold",
                image_url="ring.jpg",  # Using local image
                stock=10
            ),
            Product(
                name="Gold Chain",
                description="Classic gold chain necklace. Versatile and elegant for any occasion.",
                price=18000.00,
                category="Gold",
                image_url="exclusive collection 1.png",  # Using local image
                stock=15
            ),
            Product(
                name="Gold Earrings Set",
                description="Traditional jhumka-style gold earrings with intricate designs.",
                price=22000.00,
                category="Gold",
                image_url="women1.jpeg",  # Using local image
                stock=12
            ),
            # Silver Products
            Product(
                name="Silver Pendant Set",
                description="Elegant silver pendant set with chain. Modern and stylish design.",
                price=3500.00,
                category="Silver",
                image_url="exclusive collection 2.png",  # Using local image
                stock=18
            ),
            Product(
                name="Silver Bracelet",
                description="Delicate silver bracelet with engraved patterns. Perfect for daily wear.",
                price=2000.00,
                category="Silver",
                image_url="women1.jpeg",  # Using local image
                stock=20
            ),
            Product(
                name="Silver Anklet",
                description="Traditional silver anklet with bells. Beautiful and traditional design.",
                price=1500.00,
                category="Silver",
                image_url="ring.jpg",  # Using local image
                stock=22
            ),
            Product(
                name="Silver Nose Pin",
                description="Elegant silver nose pin with small diamond. Delicate and beautiful.",
                price=800.00,
                category="Silver",
                image_url="ring.jpg",  # Using local image
                stock=30
            ),
            # Gold Polish Silver
            Product(
                name="Gold Polish Silver Necklace",
                description="Beautiful gold-polished silver necklace that looks like gold. Affordable luxury.",
                price=5000.00,
                category="Gold Polish Silver",
                image_url="exclusive collection 3.png",  # Using local image
                stock=14
            ),
            Product(
                name="Gold Polish Silver Earrings",
                description="Elegant gold-polished silver earrings. Perfect balance of style and affordability.",
                price=2500.00,
                category="Gold Polish Silver",
                image_url="women1.jpeg",  # Using local image
                stock=16
            ),
            Product(
                name="Gold Polish Silver Ring",
                description="Stylish gold-polished silver ring. Looks like gold at a fraction of the price.",
                price=1800.00,
                category="Gold Polish Silver",
                image_url="ring.jpg",  # Using local image
                stock=19
            ),
            # Additional Products
            Product(
                name="Diamond Gold Ring",
                description="Premium diamond gold ring with multiple stones. Luxurious and elegant.",
                price=75000.00,
                category="Gold",
                image_url="ring.jpg",  # Using local image
                stock=3
            ),
            Product(
                name="Pearl Silver Necklace",
                description="Classic pearl and silver necklace. Timeless elegance and sophistication.",
                price=4500.00,
                category="Silver",
                image_url="exclusive collection 1.png",  # Using local image
                stock=10
            ),
            Product(
                name="Antique Gold Set",
                description="Complete antique gold jewelry set with necklace, earrings, and bangles. Heritage collection.",
                price=120000.00,
                category="Gold",
                image_url="exclusive collection 3.png",  # Using local image
                stock=2
            ),
            Product(
                name="Silver Mangalsutra",
                description="Traditional silver mangalsutra with black beads. Sacred and beautiful.",
                price=4000.00,
                category="Silver",
                image_url="exclusive collection 2.png",  # Using local image
                stock=12
            ),
        ]
        
        # Add or update products in database
        for product in products:
            existing = Product.query.filter_by(name=product.name).first()
            if not existing:
                db.session.add(product)
                print(f"Added product: {product.name}")
            else:
                # Update existing product's image_url
                if existing.image_url != product.image_url:
                    existing.image_url = product.image_url
                    print(f"Updated image for: {product.name} -> {product.image_url}")
                else:
                    print(f"Product already exists: {product.name}")
        
        # Sample Testimonials
        testimonials = [
            Testimonial(
                customer_name="Kiran K",
                text="Very good set of collections. Models of jewels available in Least price. The service provided by their employees is commendable. my go to place in Coimbatore for jewellery.",
                rating=5
            ),
            Testimonial(
                customer_name="Priya S",
                text="Excellent quality jewelry at affordable prices. The staff is very helpful and the designs are beautiful. Highly recommended!",
                rating=5
            ),
            Testimonial(
                customer_name="Rajesh M",
                text="Best jewelry shop in Coimbatore. Great collection of gold and silver items. Customer service is outstanding.",
                rating=5
            ),
            Testimonial(
                customer_name="Meera R",
                text="I bought a gold necklace from here and I'm extremely satisfied with the quality and craftsmanship. Will definitely shop again!",
                rating=5
            ),
            Testimonial(
                customer_name="Arun K",
                text="Amazing experience! The jewelry designs are unique and the prices are very reasonable. The staff guided me perfectly.",
                rating=5
            ),
        ]
        
        # Add testimonials to database
        for testimonial in testimonials:
            existing = Testimonial.query.filter_by(
                customer_name=testimonial.customer_name,
                text=testimonial.text
            ).first()
            if not existing:
                db.session.add(testimonial)
                print(f"Added testimonial from: {testimonial.customer_name}")
        
        # Commit all changes
        db.session.commit()
        print("\nDatabase populated successfully!")
        print(f"Total products: {Product.query.count()}")
        print(f"Total testimonials: {Testimonial.query.count()}")

if __name__ == '__main__':
    populate_database()

