import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import datetime
import os
import json
import time

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

# ---------------- CONFIG ----------------
st.set_page_config(page_title="DATA SIGHT", layout="wide")

# ---------------- USER STORAGE ----------------
USER_FILE = "users.json"

if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        json.dump({}, f)

def load_users():
    with open(USER_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "Login"

# ---------------- LOGIN UI ----------------
if not st.session_state.logged_in:

    left, center, right = st.columns([2,3,2])

    with center:
        st.markdown("## 🚀 DATA SIGHT")
        st.caption("Smart Data Analytics Platform")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("🔐 Login", use_container_width=True):
                st.session_state.auth_mode = "Login"

        with col2:
            if st.button("🆕 Signup", use_container_width=True):
                st.session_state.auth_mode = "Signup"

        st.markdown("---")

        if st.session_state.auth_mode == "Login":

            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            if st.button("Login Now", use_container_width=True):
                users = load_users()

                if username in users and users[username] == password:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error("Invalid credentials")

        elif st.session_state.auth_mode == "Signup":

            new_user = st.text_input("Create Username")
            new_pass = st.text_input("Create Password", type="password")

            if st.button("Signup Now", use_container_width=True):
                users = load_users()

                if new_user in users:
                    st.warning("Username exists")
                else:
                    users[new_user] = new_pass
                    save_users(users)
                    st.success("Account created!")

    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 DATA SIGHT")
st.sidebar.markdown(f"👤 {st.session_state.username}")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analytics", "Model Lab", "Forecast", "Profile"]
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

# ---------------- MAIN ----------------
st.title("📊 DATA SIGHT – Analytics Platform")

# ---------------- PROFILE ----------------
if menu == "Profile":

    st.subheader("👤 Profile")
    st.write("Username:", st.session_state.username)

    current = st.text_input("Current Password", type="password")
    new_pass = st.text_input("New Password", type="password")

    if st.button("Update Password"):
        users = load_users()

        if users[st.session_state.username] == current:
            users[st.session_state.username] = new_pass
            save_users(users)
            st.success("Password updated")
        else:
            st.error("Wrong password")

# ---------------- DATA ----------------
elif file:

    df = pd.read_csv(file)
    df.columns = df.columns.str.strip().str.lower()

    st.subheader("Dataset Preview")
    st.write(df.head())

    # -------- DYNAMIC COLUMN SELECTION --------
    numeric_cols = df.select_dtypes(include=['int64','float64']).columns.tolist()

    if len(numeric_cols) < 2:
        st.error("Need at least 2 numeric columns")
        st.stop()

    st.sidebar.markdown("### ⚙️ Column Selection")

    feature_cols = st.sidebar.multiselect(
        "Select Feature Columns (X)",
        numeric_cols,
        default=numeric_cols[:2]
    )

    target_col = st.sidebar.selectbox(
        "Select Target Column (y)",
        numeric_cols
    )

    # ---------------- DASHBOARD ----------------
    if menu == "Dashboard":

        st.write("### Summary")

        col1, col2 = st.columns(2)

        col1.metric("Rows", len(df))
        col2.metric("Columns", len(df.columns))

        st.write(df.describe())

    # ---------------- ANALYTICS ----------------
    elif menu == "Analytics":

        col1, col2 = st.columns(2)

        col1.plotly_chart(px.histogram(df, x=target_col))
        col2.plotly_chart(px.box(df, y=target_col))

        if len(feature_cols) >= 1:
            st.plotly_chart(px.scatter(df, x=feature_cols[0], y=target_col))

    # ---------------- MODEL LAB ----------------
    elif menu == "Model Lab":

        if len(feature_cols) == 0:
            st.warning("Select feature columns")
            st.stop()

        X = df[feature_cols]
        y = df[target_col]

        results = []

        # Linear
        X1 = X[[feature_cols[0]]]
        X_train,X_test,y_train,y_test = train_test_split(X1,y,test_size=0.2)
        results.append(["Linear", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

        # Multiple
        X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)
        results.append(["Multiple", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

        # Polynomial
        poly = PolynomialFeatures(2)
        X_poly = poly.fit_transform(X1)
        X_train,X_test,y_train,y_test = train_test_split(X_poly,y,test_size=0.2)
        results.append(["Polynomial", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

        result_df = pd.DataFrame(results, columns=["Model","R2"])

        st.dataframe(result_df)

        best = result_df.sort_values("R2", ascending=False).iloc[0]
        st.success(f"Best Model: {best['Model']}")

    # ---------------- FORECAST ----------------
    elif menu == "Forecast":

        if "date" not in df.columns and "transaction_date" not in df.columns:
            st.error("Need a date column")
            st.stop()

        date_col = "transaction_date" if "transaction_date" in df.columns else "date"

        df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
        df = df.dropna(subset=[date_col])

        df["date_ordinal"] = df[date_col].map(lambda x: x.toordinal())

        daily = df.groupby("date_ordinal")[target_col].sum().reset_index()

        model = LinearRegression().fit(daily[["date_ordinal"]], daily[target_col])

        days = st.slider("Days to Predict", 1, 30)

        future = [daily["date_ordinal"].max()+i for i in range(1,days+1)]
        future_df = pd.DataFrame({"date_ordinal": future})

        preds = model.predict(future_df)

        future_df["date"] = future_df["date_ordinal"].apply(
            lambda x: datetime.date.fromordinal(int(x))
        )
        future_df["prediction"] = preds

        st.dataframe(future_df)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=daily["date_ordinal"], y=daily[target_col], name="Actual"))
        fig.add_trace(go.Scatter(x=future_df["date_ordinal"], y=future_df["prediction"], name="Predicted"))

        st.plotly_chart(fig)

else:
    st.info("Upload dataset to start")