from flask import render_template, request
from app import app
import json

menu_makanan = [
    {"nama": "Nasi Goreng Spesial", "harga": 25000,
     "img": "https://images.unsplash.com/photo-1603133872878-684f10842740?w=500&q=80"},
    {"nama": "Ayam Bakar Madu", "harga": 30000,
     "img": "https://images.unsplash.com/photo-1598515214211-89d3c73ae83b?w=500&q=80"},
    {"nama": "Sate Ayam Madura", "harga": 22000,
     "img": "https://images.unsplash.com/photo-1555126634-323283e090fa?w=500&q=80"},
    {"nama": "Beef Burger", "harga": 45000,
     "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500&q=80"},
    {"nama": "Spaghetti Carbonara", "harga": 35000,
     "img": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=500&q=80"},
    {"nama": "Pizza Slice", "harga": 28000,
     "img": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500&q=80"},
    {"nama": "Steak Sapi Lada Hitam", "harga": 85000,
     "img": "https://images.unsplash.com/photo-1600891964092-4316c288032e?w=500&q=80"}
]

menu_minuman = [
    {"nama": "Es Teh Manis", "harga": 5000,
     "img": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=500&q=80"},
    {"nama": "Jus Alpukat", "harga": 15000,
     "img": "https://images.unsplash.com/photo-1601039641847-7857b994d704?w=500&q=80"},
    {"nama": "Kopi Latte", "harga": 18000,
     "img": "https://images.unsplash.com/photo-1541167760496-1628856ab772?w=500&q=80"},
    {"nama": "Lemon Squash", "harga": 12000,
     "img": "https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?w=500&q=80"},
    {"nama": "Milkshake Coklat", "harga": 20000,
     "img": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=500&q=80"},
    {"nama": "Es Kelapa Muda", "harga": 10000,
     "img": "https://plus.unsplash.com/premium_photo-1694557635835-263f750da52b?w=500&q=80"},
    {"nama": "Matcha Latte", "harga": 22000,
     "img": "https://images.unsplash.com/photo-1515823662972-da6a2e4d3002?w=500&q=80"}
]


@app.route("/")
def index():
    return render_template('index.html', makanan=menu_makanan, minuman=menu_minuman)


@app.route('/bayar', methods=['POST'])
def bayar():
    nama_pemesan = request.form.get('pemesan')
    cart_data = request.form.get('cart_data')

    items = []
    total_bayar = 0

    if cart_data:
        items = json.loads(cart_data)
        for item in items:
            total_bayar += item['subtotal']

    return render_template('struk.html', pemesan=nama_pemesan, items=items, total=total_bayar)
