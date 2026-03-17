import streamlit as st

st.title("Sales Calculator")

st.write("Enter the product details to calculate sales and profit.")

product_name = st.text_input("Product Name")

price = st.number_input("Selling Price per Unit", min_value=0.0)
cost = st.number_input("Cost per Unit", min_value=0.0)
quantity = st.number_input("Quantity Sold", min_value=0)

if st.button("Calculate Sales"):
    
    revenue = price * quantity
    total_cost = cost * quantity
    profit = revenue - total_cost
    
    st.subheader("Results")
    
    st.write("Product:", product_name)
    st.write("Total Revenue:", revenue)
    st.write("Total Cost:", total_cost)
    st.write("Profit:", profit)

    if profit > 0:
        st.success("You made a profit!")
    elif profit < 0:
        st.error("You incurred a loss.")
    else:
        st.info("No profit, no loss.")