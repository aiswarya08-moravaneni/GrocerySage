import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(page_title="GrocerySense", page_icon="🛒")

st.title("🛒 GrocerySense – Smart Reorder Assistant")
st.write("Predict when you’ll run out of groceries and get reminders!")

# Initialize session state
if "groceries" not in st.session_state:
    st.session_state.groceries = pd.DataFrame({
        "Item": ["Milk", "Eggs", "Rice", "Tomatoes"],
        "Last Bought": [datetime.now() - timedelta(days=2),
                        datetime.now() - timedelta(days=5),
                        datetime.now() - timedelta(days=15),
                        datetime.now() - timedelta(days=3)],
        "Frequency (days)": [3, 7, 30, 5]
    })

df = st.session_state.groceries

# Display items
st.subheader("📦 Your Items")
df_display = df.copy()
df_display["Last Bought"] = df_display["Last Bought"].dt.strftime("%Y-%m-%d")
st.dataframe(df_display)

# Predictions
st.subheader("🔮 Predicted Reminders")
today = datetime.now()
for _, row in df.iterrows():
    next_due = row["Last Bought"] + timedelta(days=row["Frequency (days)"])
    if next_due <= today:
        st.error(f"⚠️ {row['Item']} might be finished! Reorder now.")
    else:
        st.success(f"✅ {row['Item']} is fine. Next reminder: {next_due.date()}")

# Add new item
st.subheader("➕ Add New Item")
item = st.text_input("Item name")
freq = st.number_input("Reorder frequency (days)", min_value=1, max_value=60, value=7)

if st.button("Add Item"):
    if item.strip() == "":
        st.warning("⚠️ Please enter a valid item name.")
    elif item in df["Item"].values:
        st.warning(f"⚠️ {item} already exists!")
    else:
        new_row = {"Item": item, "Last Bought": today, "Frequency (days)": freq}
        st.session_state.groceries = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        st.success(f"✅ {item} added!")
        st.rerun()

# Delete item
st.subheader("🗑 Delete Item")
if len(st.session_state.groceries) > 0:
    delete_item = st.selectbox("Select item to delete", st.session_state.groceries["Item"])
    if st.button("Delete Item"):
        st.session_state.groceries = st.session_state.groceries[st.session_state.groceries["Item"] != delete_item].reset_index(drop=True)
        st.success(f"🗑 {delete_item} deleted!")
        st.rerun()
else:
    st.info("No items to delete.")
