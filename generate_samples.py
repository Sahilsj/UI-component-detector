from PIL import Image, ImageDraw
import os

os.makedirs("samples", exist_ok=True)

# Image 1: Dashboard layout
img1 = Image.new('RGB', (800, 600), color='white')
draw1 = ImageDraw.Draw(img1)

# Header
draw1.rectangle([0, 0, 800, 80], fill='#2c3e50')
draw1.text((20, 20), "Dashboard", fill='white')

# Buttons
draw1.rectangle([20, 120, 150, 160], outline='#3498db', width=2)
draw1.text((40, 130), "Button 1", fill='#333')
draw1.rectangle([170, 120, 300, 160], outline='#e74c3c', width=2)
draw1.text((190, 130), "Button 2", fill='#333')

# Cards
draw1.rectangle([20, 200, 380, 350], outline='#95a5a6', width=2)
draw1.text((30, 210), "Card 1", fill='#333')
draw1.rectangle([420, 200, 780, 350], outline='#95a5a6', width=2)
draw1.text((430, 210), "Card 2", fill='#333')

# Input field
draw1.rectangle([20, 380, 380, 420], outline='#34495e', width=2)
draw1.text((30, 390), "Input Field", fill='#999')

# Slider
draw1.rectangle([420, 380, 780, 400], fill='#ecf0f1')
draw1.ellipse([420, 375, 440, 405], fill='#3498db')

# Footer
draw1.rectangle([0, 520, 800, 600], fill='#34495e')

img1.save("samples/input-1.png")
print("✓ Created samples/input-1.png")

# Image 2: Admin panel
img2 = Image.new('RGB', (1024, 600), color='#f5f5f5')
draw2 = ImageDraw.Draw(img2)

# Navbar
draw2.rectangle([0, 0, 1024, 60], fill='#2c3e50')
draw2.text((20, 15), "Admin Panel", fill='white')

# Sidebar
draw2.rectangle([0, 60, 250, 560], fill='#34495e')
draw2.text((20, 80), "Menu", fill='white')

# Main content
draw2.rectangle([270, 80, 670, 120], outline='#3498db', width=2)
draw2.text((280, 90), "Main Heading", fill='#333')

# Form field
draw2.rectangle([270, 170, 770, 210], outline='#95a5a6', width=2)
draw2.text((280, 180), "Form Input", fill='#999')

# Submit button
draw2.rectangle([270, 220, 390, 260], fill='#27ae60')
draw2.text((290, 230), "Submit", fill='white')

img2.save("samples/input-2.png")
print("✓ Created samples/input-2.png")

# Image 3: E-commerce product grid
img3 = Image.new('RGB', (600, 600), color='white')
draw3 = ImageDraw.Draw(img3)

# Header
draw3.rectangle([0, 0, 600, 100], fill='#ecf0f1')
draw3.text((20, 30), "Products", fill='#333')

# Product cards
for i, x in enumerate([20, 300]):
    # Card
    draw3.rectangle([x, 120, x+260, 420], outline='#bdc3c7', width=2)
    # Image placeholder
    draw3.rectangle([x+10, 130, x+250, 280], fill='#d5dbdb')
    # Title
    draw3.text((x+20, 290), "Product Title", fill='#333')
    # Price
    draw3.text((x+20, 320), "$99.99", fill='#e74c3c')
    # Button
    draw3.rectangle([x+20, 350, x+240, 390], fill='#3498db')
    draw3.text((x+60, 360), "Add to Cart", fill='white')

# Footer
draw3.rectangle([0, 560, 600, 600], fill='#34495e')

img3.save("samples/input-3.png")
print("✓ Created samples/input-3.png")

print("\nAll sample images created successfully!")
