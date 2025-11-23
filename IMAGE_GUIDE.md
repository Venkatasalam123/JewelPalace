# Image Guide for Sri Rajeswari Jewel Palace

## Using Local Images

The website now uses local images from the `static/images/products/` folder. All product images, banners, and collection images are loaded from your local image files.

## Image Files

Place your product images in: `static/images/products/`

Current images in use:
- `exclusive collection 1.png` - Used for collections and some products
- `exclusive collection 2.png` - Used for collections and some products
- `exclusive collection 3.png` - Used for collections and some products
- `gift.jpeg` - Used for gift collection section
- `kid1.jpeg` - Used for kids collection section
- `man.jpeg` - Used for men collection section
- `ring.jpg` - Used for rings and banner
- `watch1.jpeg` - Used for watch banner
- `women1.jpeg` - Used for women collection and some products

## How It Works

1. **Product Images**: Set `image_url` in `populate_db.py` to the filename (e.g., `"ring.jpg"`)
2. **Banner Images**: Updated in `templates/index.html` to use local images
3. **Collection Images**: Updated in `templates/index.html` to use local images

## Adding New Images

1. Place your image file in `static/images/products/`
2. Update `populate_db.py` to reference the filename:
   ```python
   Product(
       name="Your Product Name",
       image_url="your-image.jpg",  # Just the filename
       ...
   )
   ```

## Image Formats Supported

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WebP (.webp)

## Image Sizes

The system automatically displays images at appropriate sizes:
- Product listings: 300x300px
- Product detail page: 600x600px
- Cart thumbnails: 150x150px
- Checkout thumbnails: 80x80px
- Banner images: Full width/height as needed

## Tips

1. **Optimize images** - Compress images for faster loading (aim for under 500KB)
2. **Consistent naming** - Use descriptive filenames (e.g., `gold-necklace-1.jpg`)
3. **Square images work best** - Product images are displayed in square containers
4. **High quality** - Use high-resolution images for better display quality

## Fallback

If an image URL is not provided or the file doesn't exist, the system will automatically fetch jewelry images from online sources (Unsplash) based on the product category.
