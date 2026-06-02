from django.shortcuts import render
from django.http import Http404

# Data Produk Dummy untuk simulasi database
PRODUCTS = {
    '1': {
        'name': 'Sporty Crimson X',
        'category': 'Sneakers',
        'price': 'Rp 749.000',
        'image': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?q=80&w=400&auto=format&fit=crop',
        'desc': 'Sepatu lari berperforma tinggi dengan bantalan responsif yang memberikan kenyamanan maksimal di setiap hentakan kaki Anda. Desain warna crimson yang berani membuat Anda tampil stand out.'
    },
    '2': {
        'name': 'Neon Sprint Zoom',
        'category': 'Running',
        'price': 'Rp 899.000',
        'image': 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?q=80&w=400&auto=format&fit=crop',
        'desc': 'Didesain khusus untuk pelari jarak jauh. Dilengkapi dengan rajutan upper yang bersirikulasi udara baik dan outsole karet antigelincir untuk traksi optimal.'
    },
    '3': {
        'name': 'Classic White Minimalist',
        'category': 'Casual',
        'price': 'Rp 550.000',
        'image': 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?q=80&w=400&auto=format&fit=crop',
        'desc': 'Sepatu kasual minimalis berwarna putih bersih yang sangat mudah dipadukan dengan outfit apa saja. Terbuat dari kulit sintetis premium.'
    }
}

def home(request):
    return render(request, 'index.html')

def products_view(request):
    return render(request, 'products.html')

# TAMBAHKAN FUNGSI INI:
def product_detail(request, product_id):
    product = PRODUCTS.get(str(product_id))
    if not product:
        raise Http404("Produk tidak ditemukan")
    return render(request, 'detail.html', product)