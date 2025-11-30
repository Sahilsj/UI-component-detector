from PIL import Image, ImageDraw
import os

os.makedirs("samples", exist_ok=True)

# Create a simple UI mockup
img = Image.new('RGB', (800, 600), color='white')
draw = ImageDraw.Draw(img)

# Draw header
draw.rectangle([0, 0, 800, 80], fill='#2c3e50')
draw.text((20, 20), "Dashboard", fill='white')

# Draw buttons
draw.rectangle([20, 120, 150, 160], outline='#3498db', width=2)
draw.text((40, 130), "Button 1", fill='#333')

draw.rectangle([170, 120, 300, 160], outline='#e74c3c', width=2)
draw.text((190, 130), "Button 2", fill='#333')

# Draw cards
draw.rectangle([20, 200, 380, 350], outline='#95a5a6', width=2)
draw.text((30, 210), "Card 1", fill='#333')

draw.rectangle([420, 200, 780, 350], outline='#95a5a6', width=2)
draw.text((430, 210), "Card 2", fill='#333')

# Draw text input
draw.rectangle([20, 380, 380, 420], outline='#34495e', width=2)
draw.text((30, 390), "Input Field", fill='#999')

# Draw slider
draw.rectangle([420, 380, 780, 400], fill='#ecf0f1')
draw.ellipse([420, 375, 440, 405], fill='#3498db')

img.save("samples/input-1.png")
print("✓ Created samples/input-1.png")
