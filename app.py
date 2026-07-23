None selected 

Skip to content
Using Gmail with screen readers
Enable desktop notifications for Gmail.
   OK  No thanks
1 of 10,538
Jaipur site
Inbox

Jitendra Bhojwani <jitendrabhojwani10@gmail.com>
8:47 AM (0 minutes ago)
to me

import streamlit as st
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Jaipur Connect | News, Directory & Classifieds",
    page_icon="🏰",
    layout="wide"
)

# Initialize In-Memory Session States for Interactive Posting
if "classifieds" not in st.session_state:
    st.session_state.classifieds = [
        {"type": "Buy", "title": "Looking for used MacBook Air", "desc": "Preferably M1/M2 in good condition.", "contact": "98XXXXXXXX", "date": "2026-07-22"},
        {"type": "Sell", "title": "Royal Enfield Classic 350", "desc": "2022 Model, single hand driven in C-Scheme.", "contact": "97XXXXXXXX", "date": "2026-07-23"}
    ]

if "reviews" not in st.session_state:
    st.session_state.reviews = {
        "Rawat Mishtan Bhandar": ["Best Pyaz Kachori in Jaipur! - Amit", "Gets crowded, but worth it. - Priya"],
        "Pink City Electronics": ["Great discounts on smart TVs. - Rahul"]
    }

# Helper Function for Ad Placeholders
def show_ad_banner(location="Header"):
    st.markdown(
        f"""
        <div style="background-color: #ffe0b2; padding: 15px; border-radius: 8px; border: 2px dashed #f57c00; text-align: center; margin-bottom: 20px;">
            <h4 style="color: #e65100; margin: 0;">📢 ADVERTISEMENT SPACE ({location.upper()})</h4>
            <p style="margin: 5px 0 0 0; color: #333;">Promote your business or offer here! Contact for booking: <b>📞 7073593917</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )

# Header Section
st.title("🏰 Jaipur Connect")
st.caption("Your Hub for Local Jaipur News, Business Directory & Classifieds")

# Global Top Banner Ad
show_ad_banner("Top Banner")

# Sidebar Navigation & Sidebar Ad
st.sidebar.image("https://img.icons8.com/color/96/fort.png", width=80)
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["📰 Jaipur News", "🏢 Business Directory", "🛒 Buy & Sell Marketplace"])

st.sidebar.markdown("---")
st.sidebar.markdown("### 📈 Grow Your Business")
st.sidebar.info("Want to show your ads here?\n\n**Contact:** 📞 7073593917")

# --- TAB 1: JAIPUR NEWS ---
if menu == "📰 Jaipur News":
    st.header("📰 Latest Jaipur News & Updates")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Local Headlines")
        news_items = [
            {"title": "Jaipur Metro Phase 1C Work Accelerates Near Badi Chaupar", "time": "2 hours ago", "category": "Infrastructure"},
            {"title": "Jaipur Literature Festival Dates Announced for Next Season", "time": "5 hours ago", "category": "Culture"},
            {"title": "Monsoon Tourism Surges Across Nahargarh and Jal Mahal", "time": "1 day ago", "category": "Tourism"}
        ]
        
        for item in news_items:
            with st.container():
                st.markdown(f"#### {item['title']}")
                st.caption(f"Category: {item['category']} | Posted: {item['time']}")
                st.markdown("---")

    with col2:
        show_ad_banner("News Sidebar")

# --- TAB 2: BUSINESS DIRECTORY ---
elif menu == "🏢 Business Directory":
    st.header("🏢 Jaipur Business Directory & Offers")
    
    search = st.text_input("🔍 Search Businesses or Categories (e.g., Food, Electronics, Textiles)")
    
    businesses = [
        {
            "name": "Rawat Mishtan Bhandar",
            "category": "Food & Sweets",
            "area": "Sindhi Camp",
            "launch": "Introduced new Sugar-Free Ghewar selection!",
            "discount": "FLAT 10% OFF on online orders above ₹500"
        },
        {
            "name": "Pink City Electronics",
            "category": "Electronics",
            "area": "MI Road",
            "launch": "Latest 2026 Smart Home Automation Kits available.",
            "discount": "Up to 25% OFF on Home Appliances this week!"
        }
    ]
    
    for biz in businesses:
        if search.lower() in biz['name'].lower() or search.lower() in biz['category'].lower() or search.lower() in biz['area'].lower():
            with st.expander(f"📌 **{biz['name']}** — *{biz['category']} ({biz['area']})*"):
                st.markdown(f"🚀 **Latest Launch:** {biz['launch']}")
                st.markdown(f"🏷️ **Exclusive Discount:** `{biz['discount']}`")
                
                st.markdown("---")
                st.markdown("**User Reviews:**")
                existing_reviews = st.session_state.reviews.get(biz['name'], [])
                for r in existing_reviews:
                    st.write(f"- {r}")
                
                # Add Review
                with st.form(key=f"review_form_{biz['name']}"):
                    new_rev = st.text_input("Write a review...")
                    submitted = st.form_submit_button("Submit Review")
                    if submitted and new_rev:
                        if biz['name'] not in st.session_state.reviews:
                            st.session_state.reviews[biz['name']] = []
                        st.session_state.reviews[biz['name']].append(new_rev)
                        st.success("Review added!")
                        st.rerun()

    st.markdown("---")
    show_ad_banner("Directory Footer")

# --- TAB 3: BUY & SELL MARKETPLACE ---
elif menu == "🛒 Buy & Sell Marketplace":
    st.header("🛒 Buy & Sell Marketplace (New & Used)")
    
    # Form to Post New Requirement
    with st.expander("➕ Post Your Requirement / Item for Sale"):
        with st.form("classified_form"):
            post_type = st.selectbox("I want to:", ["Buy", "Sell"])
            title = st.text_input("Title (e.g., Used iPhone 13, Looking for Sofa Set)")
            description = st.text_area("Details & Condition")
            contact = st.text_input("Contact Number / WhatsApp")
            
            submit_post = st.form_submit_button("Post Listing")
            if submit_post:
                if title and contact:
                    new_post = {
                        "type": post_type,
                        "title": title,
                        "desc": description,
                        "contact": contact,
                        "date": datetime.now().strftime("%Y-%m-%d")
                    }
                    st.session_state.classifieds.insert(0, new_post)
                    st.success("Your post is live!")
                    st.rerun()
                else:
                    st.error("Please fill in the title and contact details.")

    st.markdown("### 📋 Recent Listings")
    
    filter_type = st.radio("Filter Listings:", ["All", "Buy", "Sell"], horizontal=True)
    
    for item in st.session_state.classifieds:
        if filter_type == "All" or item["type"] == filter_type:
            badge_color = "🔴 SELL" if item['type'] == 'Sell' else "🟢 BUY"
            with st.card if hasattr(st, 'card') else st.container():
                st.markdown(f"#### **[{badge_color}] {item['title']}**")
                st.write(item['desc'])
                st.caption(f"📞 Contact: **{item['contact']}** | Posted on: {item['date']}")
                st.markdown("---")

    show_ad_banner("Classifieds Bottom")


