import streamlit as st
import random
import vendor_status

st.set_page_config(page_title="Vendor Verification", layout="wide")

st.title("🏪 Vendor Verification")

business_name = st.text_input("Business Name")
owner_name = st.text_input("Owner Name")

st.file_uploader("Shop Photo")
st.camera_input("Live Owner Selfie")

if st.button("🚀 Run Verification"):
    score = random.randint(70, 100)
    st.metric("Verification Score", f"{score}%")
    st.progress(score)

    if score >= 75:
        vendor_status.vendor_verified = True
        st.success("🎉 Vendor Approved!")

        # ✅ FILE NAME BASED NAVIGATION
        st.switch_page("pages/product_management_vendor.py")

    else:
        vendor_status.vendor_verified = False
        st.error("❌ Verification Failed")
