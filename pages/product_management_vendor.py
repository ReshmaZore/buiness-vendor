import streamlit as st
from PIL import Image
import uuid

st.set_page_config(page_title="Vendor Products | Heritedge", layout="wide")

st.title("🛍️ Vendor Product Management")

# ---------------- SESSION STATE ----------------
if "products" not in st.session_state:
    st.session_state.products = []

# ---------------- TABS ----------------
tab1, tab2 = st.tabs(["➕ Add Product", "🛒 My Products"])

# =================================================
# TAB 1 : ADD MULTIPLE PRODUCTS
# =================================================
with tab1:
    st.subheader("Add New Product")

    with st.form("add_product", clear_on_submit=True):
        name = st.text_input("Product Name")
        price = st.number_input("Price (₹)", min_value=1)
        desc = st.text_area("Short Description")
        image_file = st.file_uploader(
            "Upload Product Image",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button("Upload Product")

    if submit:
        if not name or not image_file:
            st.error("Product name and image are required")
        else:
            # Convert image to RGB to avoid issues
            image = Image.open(image_file).convert("RGB")
            product = {
                "id": str(uuid.uuid4()),
                "name": name,
                "price": price,
                "desc": desc,
                "image": image
            }
            st.session_state.products.append(product)
            st.success("Product added successfully 🎉")

# =================================================
# TAB 2 : VIEW ALL PRODUCTS (INSTAGRAM STYLE)
# =================================================
with tab2:
    st.subheader("Your Uploaded Products")

    if not st.session_state.products:
        st.info("No products uploaded yet")
    else:
        num_columns = 3  # Number of columns for Instagram style
        for idx in range(0, len(st.session_state.products), num_columns):
            cols = st.columns(num_columns)
            for col_idx, product in enumerate(st.session_state.products[idx: idx + num_columns]):
                with cols[col_idx]:
                    st.image(product["image"], use_container_width=True)
                    st.markdown(f"""
                    **{product['name']}**  
                    💰 ₹{product['price']}  
                    📝 {product['desc']}
                    """)
                    # Use a unique key combining id and idx to avoid conflicts
                    if st.button("❌ Delete", key=f"del_{product['id']}"):
                        # Remove product safely
                        st.session_state.products = [
                            p for p in st.session_state.products if p["id"] != product["id"]
                        ]
                        st.experimental_rerun()
