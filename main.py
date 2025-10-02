import streamlit as st
from src.oxylabs_client import scrape_product_details

def render_header():
    st.title("Amazon Competitor Analysis")
    st.caption("Enter your ASIN to get product insights.")


def render_input():
    asin = st.text_input("ASIN", placeholder="e.g B0B5JYJYJY")
    geo = st.text_input("Zip/postal code", placeholder="e.g 10001")
    domain = st.selectbox("Domain", [
        "com", "co.uk", "ca", "de", "fr", "it", "es", "jp", "cn"
    ])

    return asin.strip(), geo.strip(), domain

def render_product_card(product):
    with st.container(border=True):
        cols = st.columns([1, 2])

        try:
            images = product.get('images', [])
            if images and len(images) > 0:
                cols[0].image(images[0], width=200)
            else:
                cols[0].write("No images found")
        except Exception as e:
            cols[0].write(f"Error loading images: {e}")

def main():
    st.set_page_config(page_title="Amazon Competitor Analysis", page_icon="📊")
    render_header()
    asin, geo, domain = render_input()

    if st.button('Scrape Products') and asin:
        with st.spinner("Scraping products..."):
            product = scrape_product_details(asin, geo, domain)
        st.success("Scraping completed!")
        st.write(product)

if __name__ == "__main__":
    main()
    