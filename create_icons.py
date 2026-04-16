#!/usr/bin/env python3
from PIL import Image, ImageDraw
import os

# Create icons directory
icons_dir = os.path.join(os.path.dirname(__file__), 'Santa_Constacia', 'icons')
os.makedirs(icons_dir, exist_ok=True)

def create_pecas_icon():
    """Create clothing/shirt icon"""
    size = (80, 80)
    img = Image.new('RGB', size, '#FF6B6B')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple shirt shape
    # Shoulders
    draw.rectangle([15, 20, 65, 25], fill='white')
    # Body
    draw.polygon([(15, 25), (20, 35), (20, 60), (60, 60), (60, 35), (65, 25)], fill='white')
    # Collar
    draw.polygon([(35, 20), (40, 20), (45, 28), (40, 28), (35, 28)], fill='#FF6B6B')
    
    img.save(os.path.join(icons_dir, 'pecas.png'))
    print("✓ Created pecas.png (Clothing)")

def create_clientes_icon():
    """Create clients/people icon"""
    size = (80, 80)
    img = Image.new('RGB', size, '#4ECDC4')
    draw = ImageDraw.Draw(img)
    
    # Head
    draw.ellipse([25, 15, 45, 35], fill='white')
    # Body
    draw.rectangle([22, 38, 48, 55], fill='white')
    # Left arm
    draw.rectangle([15, 40, 22, 50], fill='white')
    # Right arm
    draw.rectangle([48, 40, 55, 50], fill='white')
    # Second person (slightly offset)
    draw.ellipse([42, 18, 62, 38], fill='white', outline='white')
    draw.rectangle([40, 40, 64, 55], fill='white')
    
    img.save(os.path.join(icons_dir, 'clientes.png'))
    print("✓ Created clientes.png (Clients)")

def create_vendas_icon():
    """Create shopping cart/sales icon"""
    size = (80, 80)
    img = Image.new('RGB', size, '#45B7D1')
    draw = ImageDraw.Draw(img)
    
    # Cart body (trapezoid style)
    draw.polygon([(15, 35), (20, 50), (60, 50), (65, 35)], fill='white')
    # Cart handle
    draw.arc([30, 20, 50, 40], 0, 180, fill='white', width=4)
    # Wheels
    draw.ellipse([18, 52, 28, 60], fill='white')
    draw.ellipse([52, 52, 62, 60], fill='white')
    
    img.save(os.path.join(icons_dir, 'vendas.png'))
    print("✓ Created vendas.png (Sales)")

def create_empresa_icon():
    """Create store/company icon"""
    size = (80, 80)
    img = Image.new('RGB', size, '#F7B731')
    draw = ImageDraw.Draw(img)
    
    # Roof (triangle)
    draw.polygon([(20, 35), (40, 15), (60, 35)], fill='white')
    # Building walls
    draw.rectangle([20, 35, 60, 65], fill='white')
    # Door
    draw.rectangle([35, 50, 45, 65], fill='#F7B731')
    # Windows
    draw.rectangle([25, 40, 32, 47], fill='#F7B731')
    draw.rectangle([48, 40, 55, 47], fill='#F7B731')
    
    img.save(os.path.join(icons_dir, 'empresa.png'))
    print("✓ Created empresa.png (Company/Store)")

def create_cobrancas_icon():
    """Create payment/billing icon"""
    size = (80, 80)
    img = Image.new('RGB', size, '#5F27CD')
    draw = ImageDraw.Draw(img)
    
    # Card body
    draw.rectangle([15, 25, 65, 55], fill='white', outline='white', width=2)
    # Card chip
    draw.rectangle([20, 30, 30, 40], fill='#5F27CD', outline='white', width=2)
    # Magnetic stripe
    draw.rectangle([15, 48, 65, 52], fill='#333333')
    # Dollar sign
    draw.text((42, 32), '$', fill='#5F27CD', font=None)
    
    img.save(os.path.join(icons_dir, 'cobrancas.png'))
    print("✓ Created cobrancas.png (Payments/Billing)")

# Create all icons
create_pecas_icon()
create_clientes_icon()
create_vendas_icon()
create_empresa_icon()
create_cobrancas_icon()

print("\n✅ All icons created successfully with proper imagery!")
