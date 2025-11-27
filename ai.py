import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="AI Product Finder",
    page_icon="🛒",
    layout="wide"
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }
    
    .product-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border: 1px solid #eee;
        transition: all 0.3s ease;
    }
    
    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
    
    .product-title {
        font-size: 1rem;
        font-weight: 600;
        color: #1a1a2e;
        margin-bottom: 0.8rem;
        line-height: 1.4;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
    }
    
    .product-price {
        font-size: 1.4rem;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    
    .product-rating {
        color: #ffc107;
        font-size: 0.9rem;
        margin-bottom: 0.8rem;
    }
    
    .buy-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.6rem 1.5rem;
        border-radius: 25px;
        text-decoration: none;
        font-weight: 500;
        display: inline-block;
        transition: all 0.3s ease;
    }
    
    .buy-button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        color: white;
    }
    
    .search-section {
        background: #f8f9ff;
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        border: 2px solid #e8ecff;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.8rem 3rem;
        border-radius: 30px;
        font-weight: 600;
        font-size: 1.1rem;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 5px 25px rgba(102, 126, 234, 0.4);
    }
    
    .platform-badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .amazon-badge {
        background: #ff9900;
        color: #111;
    }
    
    .flipkart-badge {
        background: #2874f0;
        color: white;
    }
    
    .results-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #1a1a2e;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        display: inline-block;
    }
    
    div[data-testid="stHorizontalBlock"] {
        gap: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_KEY = "69282d6859e037f01e1ddc6e"
AMAZON_URL = "https://api.scrapingdog.com/amazon/search"
FLIPKART_URL = "https://api.scrapingdog.com/flipkart/search"

def search_products(query, platform="amazon"):
    """Search for products on the specified platform"""
    url = AMAZON_URL if platform == "amazon" else FLIPKART_URL
    
    params = {
        "api_key": API_KEY,
        "page": 1,
        "country": "in",
        "domain": "in",
        "query": query
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}

def display_product_card(product, platform):
    """Display a single product card"""
    title = product.get('title', 'No title available')
    price = product.get('price', 'Price not available')
    rating = product.get('rating', 'N/A')
    url = product.get('url', '#')
    image = product.get('image', product.get('thumbnail', ''))
    
    badge_class = "amazon-badge" if platform == "amazon" else "flipkart-badge"
    badge_text = "Amazon" if platform == "amazon" else "Flipkart"
    
    st.markdown(f"""
    <div class="product-card">
        <span class="platform-badge {badge_class}">{badge_text}</span>
        <div class="product-title">{title[:100]}{'...' if len(title) > 100 else ''}</div>
        <div class="product-price">{price}</div>
        <div class="product-rating">⭐ {rating if rating != 'N/A' else 'No ratings yet'}</div>
        <a href="{url}" target="_blank" class="buy-button">View Product →</a>
    </div>
    """, unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🛒 AI Product Finder</h1>
    <p>Find the best products from Amazon & Flipkart with AI-powered search</p>
</div>
""", unsafe_allow_html=True)

# Search Form
st.markdown('<div class="search-section">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    product_query = st.text_input("🔍 What are you looking for?", value="running shoes", placeholder="e.g., running shoes")
    product_type = st.text_input("📦 Product Type", value="sport shoes", placeholder="e.g., sport shoes")
    product_color = st.text_input("🎨 Color Preference", value="black", placeholder="e.g., black")

with col2:
    product_price = st.text_input("💰 Max Budget (₹)", value="1200", placeholder="e.g., 1200")
    product_gender = st.selectbox("👤 Gender", ["Men", "Women", "Boys", "Girls", "Unisex"], index=0)
    product_size = st.text_input("📏 Size", value="9", placeholder="e.g., 9")

# Platform selection
platform = st.radio(
    "🏪 Select Platform",
    ["Amazon", "Flipkart", "Both"],
    horizontal=True
)

st.markdown('</div>', unsafe_allow_html=True)

# Search Button
search_clicked = st.button("🚀 Search Products", use_container_width=True)

if search_clicked and product_query:
    # Build search query
    query_parts = [product_query]
    if product_type:
        query_parts.append(product_type)
    if product_color:
        query_parts.append(product_color)
    if product_price:
        query_parts.append(f"under {product_price}")
    if product_gender:
        query_parts.append(f"for {product_gender.lower()}")
    if product_size:
        query_parts.append(f"size {product_size}")
    
    full_query = " ".join(query_parts)
    
    st.info(f"🔎 Searching for: **{full_query}**")
    
    with st.spinner("Finding the best products for you..."):
        if platform == "Amazon" or platform == "Both":
            st.markdown('<p class="results-header">🛒 Amazon Results</p>', unsafe_allow_html=True)
            amazon_results = search_products(full_query, "amazon")
            
            if "error" in amazon_results:
                st.error(f"Amazon Error: {amazon_results['error']}")
            elif "results" in amazon_results and amazon_results["results"]:
                cols = st.columns(3)
                for i, product in enumerate(amazon_results["results"][:6]):
                    with cols[i % 3]:
                        display_product_card(product, "amazon")
            else:
                st.warning("No products found on Amazon")
        
        if platform == "Flipkart" or platform == "Both":
            st.markdown('<p class="results-header">🛍️ Flipkart Results</p>', unsafe_allow_html=True)
            flipkart_results = search_products(full_query, "flipkart")
            
            if "error" in flipkart_results:
                st.error(f"Flipkart Error: {flipkart_results['error']}")
            elif "results" in flipkart_results and flipkart_results["results"]:
                cols = st.columns(3)
                for i, product in enumerate(flipkart_results["results"][:6]):
                    with cols[i % 3]:
                        display_product_card(product, "flipkart")
            else:
                st.warning("No products found on Flipkart")

elif search_clicked:
    st.warning("⚠️ Please enter a product to search for!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 1rem;">
    <p>Made with ❤️ using Streamlit | AI Product Finder</p>
</div>
""", unsafe_allow_html=True)
