import os, re
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from streamlit_option_menu import option_menu

st.set_page_config(page_title="Flipkart Analytics", layout="wide")
T = "flipkart_other_products"
STOCK = ["In Stock", "Out of Stock", "Limited Stock"]

@st.cache_resource
def get_engine():
    return create_engine(URL.create("mysql+pymysql", username="root",
        password=os.getenv("MYSQL_PASSWORD", ""), host="localhost", database="flipkart_db"))

def read(sql, params=None):
    with get_engine().connect() as con:
        return pd.read_sql(text(sql), con, params=params)

def write(sql, params):
    with get_engine().begin() as con:
        con.execute(text(sql), params)

def filtered(data):
    with st.expander("Filters", expanded=True):
        cols = st.columns(3)
        for i, c in enumerate(["category", "sub_category", "brand", "seller_name", "stock_status"]):
            pick = cols[i % 3].multiselect(c, sorted(data[c].dropna().unique()))
            if pick:
                data = data[data[c].isin(pick)]
        for i, c in enumerate(["rating", "discount_price", "discount_percentage"]):
            if data.empty:
                break
            lo, hi = float(data[c].min()), float(data[c].max())
            if lo < hi:
                a, b = cols[i].slider(c, lo, hi, (lo, hi))
                data = data[data[c].between(a, b)]
    return data

def chart(series, title):
    d = series.reset_index()
    d.columns = ["name", "value"]
    st.plotly_chart(px.bar(d, x="name", y="value", title=title))

with st.sidebar:
    page = option_menu("Flipkart", ["Dashboard", "Data Explorer", "Analysis", "CRUD Operations", "SQL Query Explorer"])

df = read(f"SELECT * FROM {T}")

if page in ["Dashboard", "Data Explorer", "Analysis"]:
    st.title(page)
    d = filtered(df)
    if d.empty:
        st.warning("No products match these filters.")
        st.stop()

if page == "Dashboard":
    k = st.columns(4)
    k[0].metric("Total products", len(d))
    k[1].metric("Average rating", round(d.rating.mean(), 2))
    k[2].metric("Average discount %", round(d.discount_percentage.mean(), 2))
    k[3].metric("Average retail price", round(d.retail_price.mean(), 2))
    chart(d.category.value_counts().head(15), "Products by category")
    st.plotly_chart(px.pie(d, names="stock_status", hole=0.4, title="Stock status"))
    st.plotly_chart(px.pie(d, names="rating_category", hole=0.4, title="Rating category"))
    st.subheader("Key insights")
    st.write(f"- Most listed category: {d.category.mode()[0]}")
    st.write(f"- Highest average discount: {d.groupby('category').discount_percentage.mean().idxmax()}")
    st.write(f"- Highest average rating: {d.groupby('category').rating.mean().idxmax()}")

elif page == "Data Explorer":
    st.dataframe(d)
    st.download_button("Download CSV", d.to_csv(index=False), "filtered_products.csv", "text/csv")

elif page == "Analysis":
    tabs = st.tabs(["Product", "Category", "Brand", "Pricing", "Discount", "Seller"])
    with tabs[0]:
        st.dataframe(d.sort_values(["rating", "num_reviews"], ascending=False).head(20))
        st.plotly_chart(px.scatter(d, x="rating", y="num_reviews"))
    with tabs[1]:
        chart(d.category.value_counts().head(15), "Listings")
        chart(d.groupby("category").rating.mean().nlargest(15), "Average rating")
    with tabs[2]:
        chart(d.brand.value_counts().head(15), "Top brands")
    with tabs[3]:
        prices = d.groupby("category")[["retail_price", "discount_price"]].mean().reset_index()
        st.plotly_chart(px.bar(prices, x="category", y=["retail_price", "discount_price"], barmode="group"))
    with tabs[4]:
        chart(d.groupby("category").discount_percentage.mean().nlargest(15), "Average discount %")
        st.dataframe(d.nlargest(20, "discount_amount"))
    with tabs[5]:
        chart(d.seller_name.value_counts().head(15), "Listings by seller")
        st.dataframe(d.groupby("seller_name").agg(listings=("product_id", "count"), avg_rating=("rating", "mean"),
            avg_discount=("discount_percentage", "mean"), reviews=("num_reviews", "sum")))

elif page == "CRUD Operations":
    st.title(page)
    action = st.radio("Action", ["Create", "Read", "Update", "Delete"], horizontal=True)
    if action == "Create":
        with st.form("create"):
            p = {c: st.text_input(c).strip() for c in ["product_name", "category", "sub_category", "brand", "seller_name"]}
            p["retail_price"] = st.number_input("retail_price", min_value=1.0)
            p["discount_price"] = st.number_input("discount_price", min_value=1.0)
            p["rating"] = st.number_input("rating", 0.0, 5.0)
            p["num_reviews"] = st.number_input("num_reviews", min_value=0, step=1)
            p["stock_status"] = st.selectbox("stock_status", STOCK)
            if st.form_submit_button("Add"):
                if not p["product_name"] or p["discount_price"] > p["retail_price"]:
                    st.error("Name is required and discount price cannot exceed retail price.")
                else:
                    diff = p["retail_price"] - p["discount_price"]
                    p.update(discount_amount=diff, price_difference=diff,
                             discount_percentage=round(diff * 100 / p["retail_price"], 2),
                             rating_category="Excellent" if p["rating"] >= 4.5 else "Good" if p["rating"] >= 4 else "Average")
                    write(f"INSERT INTO {T} ({','.join(p)}) VALUES ({','.join(':' + c for c in p)})", p)
                    st.success("Product added")
    else:
        pid = int(st.number_input("product_id", min_value=1, step=1))
        row = read(f"SELECT * FROM {T} WHERE product_id=:id", {"id": pid})
        st.dataframe(row)
        if row.empty:
            st.info("No product with this ID.")
        elif action == "Update":
            r = row.iloc[0]
            price = st.number_input("New discount_price", min_value=1.0, value=max(1.0, float(r.discount_price)))
            status = st.selectbox("New stock_status", STOCK)
            if st.button("Update"):
                if price > r.retail_price:
                    st.error("Discount price cannot exceed retail price.")
                else:
                    write(f"""UPDATE {T} SET discount_price=:p, stock_status=:s,
                        discount_amount=retail_price-:p, price_difference=retail_price-:p,
                        discount_percentage=ROUND((retail_price-:p)*100/retail_price,2)
                        WHERE product_id=:id""", {"p": price, "s": status, "id": pid})
                    st.success("Updated")
        elif action == "Delete":
            if st.checkbox("I confirm deletion") and st.button("Delete"):
                write(f"DELETE FROM {T} WHERE product_id=:id", {"id": pid})
                st.success("Deleted")

else:
    st.title(page)
    parts = re.split(r"^-- (Q\d+:.*)$", open("queries.sql").read(), flags=re.M)[1:]
    queries = {parts[i]: parts[i + 1].strip().rstrip(";") for i in range(0, len(parts), 2)}
    name = st.selectbox("Query", list(queries))
    st.code(queries[name], language="sql")
    st.dataframe(read(queries[name]))
