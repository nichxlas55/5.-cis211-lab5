# CIS 211 Lab 5 - Bright Bakery Interactive Order Calculator
# Complete the TODO sections using the Lab 5 instructions.
# Add at least THREE explanatory comments of your own.

import streamlit as st
import pandas as pd
# Supplied data: keep these products, prices and sample counts unchanged.
menu = {
    "cupcake": 3.75,
    "cookie": 2.00,
    "muffin": 2.75,
    "scone": 3.25,
    "brownie": 3.00,
}

sample_sales = {
    "Product": ["cupcake", "cookie", "muffin", "scone", "brownie"],
    "Units sold": [18, 30, 12, 10, 15],
}


def apply_discount(subtotal):
    """Return the remaining item subtotal after any eligible discount."""
    # TODO 1: Follow Step 4. Replace pass with your calculation and return.
    if subtotal >= 50:
        return round(subtotal * 0.90, 2)
    else:
        return subtotal


def shipping_fee(subtotal):
    """Return the Delivery fee, using the ORIGINAL item subtotal."""
    # TODO 2: Follow Step 4. Replace pass with your decision and return.
     if subtotal >= 35:
        return 0.0
    else:
        return 5.99


st.title("Bright Bakery Interactive Order Calculator")
st.caption("A class practice app that calculates a quote.")
st.info("Starter file loaded. Complete the TODO sections before submitting.")

# TODO 3 - Step 5: Put the required controls in a sidebar.
# Collect customer_name, product, quantity, fulfillment and show_chart.
# Keep quantity an integer from 1 through 30.
with st.sidebar:
    st.header("Order options")

    customer_name = st.text_input("Customer name or nickname")

    product = st.selectbox("Product", list(menu.keys()))

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        max_value=30,
        value=1,
        step=1
    )

    fulfillment = st.selectbox("Fulfillment", ["Pickup", "Delivery"])

    show_chart = st.checkbox("Show sample sales chart", value=True)


# TODO 4 - Step 6: Calculate unit_price, subtotal and discounted_subtotal.
# Call your functions. Calculate discount_amount, delivery_fee and total.
# Pickup costs 0; Delivery uses shipping_fee(subtotal).

unit_price = menu[product]
subtotal = unit_price * quantity

discounted_subtotal = apply_discount(subtotal)
discount_amount = round(subtotal - discounted_subtotal, 2)

if fulfillment == "Pickup":
    delivery_fee = 0.0
else:
    delivery_fee = shipping_fee(subtotal)

total = round(discounted_subtotal + delivery_fee, 2)

# TODO 5 - Step 7: Show the quote in two columns with dollars to 2 decimals.
# Include product, quantity, unit price, fulfillment, subtotal, discount,
# delivery fee and final total. Keep this outside the button block.

st.header("Current quote")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Order details")
    st.write("Product:", product.title())
    st.write("Quantity:", quantity)
    st.write(f"Unit price: ${unit_price:.2f}")
    st.write("Fulfillment:", fulfillment)

with col2:
    st.subheader("Amounts")
    st.write(f"Original item subtotal: ${subtotal:.2f}")
    st.write(f"Discount amount: ${discount_amount:.2f}")
    st.write(f"Delivery fee: ${delivery_fee:.2f}")
    st.metric("Final total", f"${total:.2f}")


# TODO 6 - Step 8: Build and display the menu table from the menu dictionary.
# Add a clearly labeled fictional sample-sales chart controlled by show_chart.

st.header("Bakery Menu")

menu_data = {
    "Product": list(menu.keys()),
    "Price": list(menu.values())
}

menu_df = pd.DataFrame(menu_data)

st.dataframe(menu_df, hide_index=True)


# TODO 7 - Step 9: Add a Check quote button.
# Warn if customer_name is blank or spaces only. Otherwise show a check message.
# Do not claim that an order was saved, submitted or paid for.

if st.button("Check quote"):
    if customer_name.strip() == "":
        st.warning("Please enter your name before checking your quote.")
    else:
        st.success(f"Quote prepared for {customer_name.strip()}!")

        st.info("This app does not save orders or accept payments.")


# TODO 8: Test, add your own comments and remove the starter info message.
# Do not upload your submission report or screenshots to this public repository.
