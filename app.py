<<<<<<< HEAD
# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# import datetime
# import os
# import json


# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.metrics import r2_score

# # ---------------- CONFIG ----------------
# st.set_page_config(page_title="DATA SIGHT", layout="wide")

# # ---------------- USER STORAGE ----------------
# USER_FILE = "users.json"

# if not os.path.exists(USER_FILE):
#     with open(USER_FILE, "w") as f:
#         json.dump({}, f)

# def load_users():
#     with open(USER_FILE, "r") as f:
#         return json.load(f)

# def save_users(users):
#     with open(USER_FILE, "w") as f:
#         json.dump(users, f)

# # ---------------- SESSION ----------------
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False

# if "auth_mode" not in st.session_state:
#     st.session_state.auth_mode = "Login"

# # ---------------- LOGIN UI ----------------
# if not st.session_state.logged_in:

#     left, center, right = st.columns([2,3,2])

#     with center:
#         st.markdown("## 🚀 DATA SIGHT")
#         st.caption("Smart Data Analytics Platform")

#         col1, col2 = st.columns(2)

#         with col1:
#             if st.button("🔐 Login", use_container_width=True):
#                 st.session_state.auth_mode = "Login"

#         with col2:
#             if st.button("🆕 Signup", use_container_width=True):
#                 st.session_state.auth_mode = "Signup"

#         st.markdown("---")

#         if st.session_state.auth_mode == "Login":

#             username = st.text_input("Username")
#             password = st.text_input("Password", type="password")

#             if st.button("Login Now", use_container_width=True):
#                 users = load_users()

#                 if username in users and users[username] == password:
#                     st.session_state.logged_in = True
#                     st.session_state.username = username
#                     st.rerun()
#                 else:
#                     st.error("Invalid credentials")

#         elif st.session_state.auth_mode == "Signup":

#             new_user = st.text_input("Create Username")
#             new_pass = st.text_input("Create Password", type="password")

#             if st.button("Signup Now", use_container_width=True):
#                 users = load_users()

#                 if new_user in users:
#                     st.warning("Username exists")
#                 else:
#                     users[new_user] = new_pass
#                     save_users(users)
#                     st.success("Account created!")

#     st.stop()

# # ---------------- SIDEBAR ------------------
# st.sidebar.title("📊 DATA SIGHT")
# st.sidebar.markdown(f"👤 {st.session_state.username}")

# menu = st.sidebar.radio(
#     "Navigation",
#     ["Dashboard", "Analytics", "Model Lab", "Forecast", "Profile"]
# )

# if st.sidebar.button("Logout"):
#     st.session_state.logged_in = False
#     st.rerun()

# file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

# # ---------------- MAIN ----------------
# st.title("📊 DATA SIGHT – Analytics Platform")

# # ---------------- PROFILE ----------------
# if menu == "Profile":

#     st.subheader("👤 Profile")
#     st.write("Username:", st.session_state.username)

#     current = st.text_input("Current Password", type="password")
#     new_pass = st.text_input("New Password", type="password")

#     if st.button("Update Password"):
#         users = load_users()

#         if users[st.session_state.username] == current:
#             users[st.session_state.username] = new_pass
#             save_users(users)
#             st.success("Password updated")
#         else:
#             st.error("Wrong password")

# # ---------------- DATA ----------------
# elif file:

#     df = pd.read_csv(file)
#     df.columns = df.columns.str.strip().str.lower()

#     st.subheader("Dataset Preview")
#     st.write(df.head())

#     # -------- DYNAMIC COLUMN SELECTION --------
#     numeric_cols = df.select_dtypes(include=['int64','float64']).columns.tolist()

#     if len(numeric_cols) < 2:
#         st.error("Need at least 2 numeric columns")
#         st.stop()

#     st.sidebar.markdown("### ⚙️ Column Selection")

#     feature_cols = st.sidebar.multiselect(
#         "Select Feature Columns (X)",
#         numeric_cols,
#         default=numeric_cols[:2]
#     )

#     target_col = st.sidebar.selectbox(
#         "Select Target Column (y)",
#         numeric_cols
#     )

#     # ---------------- DASHBOARD ----------------
#     if menu == "Dashboard":

#         st.write("### Summary")

#         col1, col2 = st.columns(2)

#         col1.metric("Rows", len(df))
#         col2.metric("Columns", len(df.columns))

#         st.write(df.describe())

#     # ---------------- ANALYTICS ----------------
#     elif menu == "Analytics":

#         col1, col2 = st.columns(2)

#         col1.plotly_chart(px.histogram(df, x=target_col))
#         col2.plotly_chart(px.box(df, y=target_col))

#         if len(feature_cols) >= 1:
#             st.plotly_chart(px.scatter(df, x=feature_cols[0], y=target_col))

#     # ---------------- MODEL LAB ----------------
#     elif menu == "Model Lab":

#         if len(feature_cols) == 0:
#             st.warning("Select feature columns")
#             st.stop()

#         X = df[feature_cols]
#         y = df[target_col]

#         results = []

#         # Linear
#         X1 = X[[feature_cols[0]]]
#         X_train,X_test,y_train,y_test = train_test_split(X1,y,test_size=0.2)
#         results.append(["Linear", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

#         # Multiple
#         X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)
#         results.append(["Multiple", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

#         # Polynomial
#         poly = PolynomialFeatures(2)
#         X_poly = poly.fit_transform(X1)
#         X_train,X_test,y_train,y_test = train_test_split(X_poly,y,test_size=0.2)
#         results.append(["Polynomial", r2_score(y_test, LinearRegression().fit(X_train,y_train).predict(X_test))])

#         result_df = pd.DataFrame(results, columns=["Model","R2"])

#         st.dataframe(result_df)

#         best = result_df.sort_values("R2", ascending=False).iloc[0]
#         st.success(f"Best Model: {best['Model']}")

#     # ---------------- FORECAST ----------------
#     elif menu == "Forecast":

#         if "date" not in df.columns and "transaction_date" not in df.columns:
#             st.error("Need a date column")
#             st.stop()

#         date_col = "transaction_date" if "transaction_date" in df.columns else "date"

#         df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
#         df = df.dropna(subset=[date_col])

#         df["date_ordinal"] = df[date_col].map(lambda x: x.toordinal())

#         daily = df.groupby("date_ordinal")[target_col].sum().reset_index()

#         model = LinearRegression().fit(daily[["date_ordinal"]], daily[target_col])

#         days = st.slider("Days to Predict", 1, 30)

#         future = [daily["date_ordinal"].max()+i for i in range(1,days+1)]
#         future_df = pd.DataFrame({"date_ordinal": future})

#         preds = model.predict(future_df)

#         future_df["date"] = future_df["date_ordinal"].apply(
#             lambda x: datetime.date.fromordinal(int(x))
#         )
#         future_df["prediction"] = preds

#         st.dataframe(future_df)

#         fig = go.Figure()
#         fig.add_trace(go.Scatter(x=daily["date_ordinal"], y=daily[target_col], name="Actual"))
#         fig.add_trace(go.Scatter(x=future_df["date_ordinal"], y=future_df["prediction"], name="Predicted"))

#         st.plotly_chart(fig)

# else:
#     st.info("Upload dataset to start")


import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

import os
import json
import hmac
import hashlib
import secrets
from io import BytesIO
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)


# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DATA SIGHT",
    page_icon="📊",
    layout="wide"
)

USER_FILE = Path("users.json")

NUMERIC_COLUMNS = [
    "requests",
    "errors",
    "p95_ms",
    "cost_usd"
]

st.title("📊 DATA SIGHT – Analytics Platform")


# =====================================================
# USER STORAGE
# =====================================================

def load_users():

    if not USER_FILE.exists():
        return {}

    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:
            users = json.load(f)

        if not isinstance(users, dict):
            raise ValueError("Invalid users.json structure")

        return users

    except (json.JSONDecodeError, OSError, ValueError) as e:
        raise RuntimeError(
            f"Unable to read user database: {e}"
        )


def save_users(users):

    temp_file = USER_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4)

    os.replace(temp_file, USER_FILE)


# =====================================================
# PASSWORD SECURITY
# =====================================================

def hash_password(password):

    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        310000
    ).hex()

    return f"pbkdf2_sha256${salt}${password_hash}"


def verify_password(password, stored_password):

    # New hashed password
    if isinstance(stored_password, str) and stored_password.startswith(
        "pbkdf2_sha256$"
    ):

        try:
            algorithm, salt, original_hash = stored_password.split("$")

            if algorithm != "pbkdf2_sha256":
                return False

            calculated_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                bytes.fromhex(salt),
                310000
            ).hex()

            return hmac.compare_digest(
                calculated_hash,
                original_hash
            )

        except (ValueError, TypeError):
            return False

    # Legacy plaintext password migration
    if isinstance(stored_password, str):

        if hmac.compare_digest(password, stored_password):
            return True

    return False


# =====================================================
# SESSION STATE
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "Login"

if "username" not in st.session_state:
    st.session_state.username = ""


# =====================================================
# LOGIN / SIGNUP
# =====================================================

if not st.session_state.logged_in:

    left, center, right = st.columns([2, 3, 2])

    with center:

        st.markdown("## 🚀 DATA SIGHT")
        st.caption("Smart Data Analytics Platform")

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "🔐 Login",
                use_container_width=True
            ):
                st.session_state.auth_mode = "Login"

        with col2:
            if st.button(
                "🆕 Signup",
                use_container_width=True
            ):
                st.session_state.auth_mode = "Signup"

        st.divider()

        try:
            users = load_users()
        except RuntimeError as e:
            st.error(str(e))
            st.stop()

        if st.session_state.auth_mode == "Login":

            username = st.text_input(
                "Username",
                key="login_username"
            ).strip()

            password = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )

            if st.button(
                "Login Now",
                use_container_width=True
            ):

                stored_password = users.get(username)

                if (
                    username
                    and stored_password is not None
                    and verify_password(password, stored_password)
                ):

                    # Migrate legacy plaintext password
                    if not stored_password.startswith("pbkdf2_sha256$"):
                        users[username] = hash_password(password)
                        save_users(users)

                    st.session_state.logged_in = True
                    st.session_state.username = username

                    st.rerun()

                else:
                    st.error("Invalid username or password")

        else:

            new_user = st.text_input(
                "Create Username",
                key="signup_username"
            ).strip()

            new_pass = st.text_input(
                "Create Password",
                type="password",
                key="signup_password"
            )

            confirm_pass = st.text_input(
                "Confirm Password",
                type="password",
                key="confirm_password"
            )

            if st.button(
                "Signup Now",
                use_container_width=True
            ):

                if not new_user or not new_pass:
                    st.warning("Username and password are required")

                elif len(new_user) < 3:
                    st.warning("Username must have at least 3 characters")

                elif len(new_pass) < 8:
                    st.warning("Password must have at least 8 characters")

                elif new_pass != confirm_pass:
                    st.error("Passwords do not match")

                elif new_user in users:
                    st.warning("Username already exists")

                else:

                    users[new_user] = hash_password(new_pass)
                    save_users(users)

                    st.success("Account created successfully!")

                    st.session_state.auth_mode = "Login"
                    st.rerun()

    st.stop()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("📊 DATA SIGHT")

st.sidebar.markdown(
    f"👤 {st.session_state.username}"
)

st.sidebar.divider()

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analytics",
        "Model Lab",
        "Forecast",
        "Data Quality",
        "Profile"
    ]
)

if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.session_state.username = ""

    st.rerun()


# =====================================================
# FILE UPLOAD
# =====================================================

uploaded_file = st.sidebar.file_uploader(
    "Upload Dataset",
    type=["csv", "json"]
)


# =====================================================
# DATA LOADING
# =====================================================

def load_dataset(file):

    raw_data = file.getvalue()

    if not raw_data:
        raise ValueError("Uploaded file is empty")

    if file.name.lower().endswith(".json"):

        data = json.loads(raw_data.decode("utf-8-sig"))

        if isinstance(data, list):
            df = pd.DataFrame(data)

        elif isinstance(data, dict):
            # Also support a JSON object containing records
            if isinstance(data.get("data"), list):
                df = pd.DataFrame(data["data"])
            elif isinstance(data.get("records"), list):
                df = pd.DataFrame(data["records"])
            else:
                df = pd.DataFrame([data])

        else:
            raise ValueError(
                "JSON must contain an array of records or an object"
            )

    elif file.name.lower().endswith(".csv"):

        df = pd.read_csv(BytesIO(raw_data))

    else:
        raise ValueError("Unsupported file format")

    if df.empty:
        raise ValueError("Dataset contains no records")

    if len(df.columns) == 0:
        raise ValueError("Dataset contains no columns")

    # Normalize column names
    df.columns = [
        str(col).strip().lower()
        for col in df.columns
    ]

    if df.columns.duplicated().any():
        raise ValueError("Dataset contains duplicate column names")

    # Convert known numeric fields
    for col in NUMERIC_COLUMNS:

        if col in df.columns:

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    # Normalize service names
    if "service" in df.columns:

        df["service"] = (
            df["service"]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    # Normalize region names
    if "region" in df.columns:

        df["region"] = (
            df["region"]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    return df


# =====================================================
# MAIN APPLICATION
# =====================================================

if uploaded_file is None:

    st.info("Upload a CSV or JSON dataset to start.")

    st.markdown(
        """
        ### Welcome to DATA SIGHT

        Your analytics platform supports:

        - Dataset exploration
        - Interactive visualizations
        - Machine learning
        - Time-series forecasting
        - Data quality analysis
        """
    )

    st.stop()


# =====================================================
# LOAD AND VALIDATE DATA
# =====================================================

try:

    raw_df = load_dataset(uploaded_file)

except Exception as e:

    st.error(f"Dataset loading failed: {e}")
    st.stop()


# =====================================================
# DATA CLEANING OPTIONS
# =====================================================

st.sidebar.divider()
st.sidebar.subheader("Data Cleaning")

remove_duplicates = st.sidebar.checkbox(
    "Remove exact duplicate rows",
    value=True
)

exclude_negative_cost = st.sidebar.checkbox(
    "Exclude negative cost records",
    value=False
)

df = raw_df.copy()

duplicate_count = int(df.duplicated().sum())

if remove_duplicates:

    df = df.drop_duplicates().copy()

negative_cost_count = 0

if "cost_usd" in df.columns:

    negative_cost_count = int(
        (df["cost_usd"] < 0).sum()
    )

    if exclude_negative_cost:

        df = df[
            df["cost_usd"].isna()
            | (df["cost_usd"] >= 0)
        ].copy()


if df.empty:

    st.error("No records remain after data cleaning.")
    st.stop()


# =====================================================
# DATE HANDLING
# =====================================================

date_col = None

for candidate in ["date", "transaction_date"]:

    if candidate in df.columns:
        date_col = candidate
        break

if date_col:

    df[date_col] = pd.to_datetime(
        df[date_col],
        errors="coerce"
    )


# =====================================================
# DYNAMIC NUMERIC COLUMNS
# =====================================================

numeric_cols = df.select_dtypes(
    include="number"
).columns.tolist()


# =====================================================
# PROFILE
# =====================================================

if menu == "Profile":

    st.subheader("👤 User Profile")

    st.write(
        "Username:",
        st.session_state.username
    )

    current_pass = st.text_input(
        "Current Password",
        type="password"
    )

    new_pass = st.text_input(
        "New Password",
        type="password"
    )

    confirm_new_pass = st.text_input(
        "Confirm New Password",
        type="password"
    )

    if st.button("Update Password"):

        try:
            users = load_users()
        except RuntimeError as e:
            st.error(str(e))
            st.stop()

        username = st.session_state.username

        if not verify_password(
            current_pass,
            users.get(username, "")
        ):

            st.error("Current password is incorrect")

        elif len(new_pass) < 8:

            st.warning("New password must have at least 8 characters")

        elif new_pass != confirm_new_pass:

            st.error("New passwords do not match")

        else:

            users[username] = hash_password(new_pass)
            save_users(users)

            st.success("Password updated successfully!")


# =====================================================
# DATA QUALITY
# =====================================================

elif menu == "Data Quality":

    st.subheader("🔍 Data Quality Report")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Original Rows", len(raw_df))

    col2.metric("Current Rows", len(df))

    col3.metric("Duplicate Rows", duplicate_count)

    col4.metric("Negative Costs", negative_cost_count)

    st.divider()

    st.write("### Missing Values")

    missing_df = pd.DataFrame({
        "Column": raw_df.columns,
        "Missing Values": raw_df.isnull().sum().values,
        "Missing Percentage": (
            raw_df.isnull().mean().values * 100
        ).round(2)
    })

    st.dataframe(
        missing_df,
        use_container_width=True,
        hide_index=True
    )

    st.write("### Numeric Column Summary")

    st.dataframe(
        df.select_dtypes(include="number").describe().T,
        use_container_width=True
    )

    st.write("### Dataset Preview")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

    if negative_cost_count > 0:

        st.warning(
            "Negative costs were detected. "
            "Verify these records before treating cost totals as reliable."
        )


# =====================================================
# DASHBOARD
# =====================================================

elif menu == "Dashboard":

    st.subheader("📊 Dashboard Overview")

    if not numeric_cols:

        st.warning("No numeric columns found in the dataset.")
        st.stop()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Rows",
        f"{len(df):,}"
    )

    col2.metric(
        "Total Columns",
        len(df.columns)
    )

    if "requests" in df.columns:

        col3.metric(
            "Total Requests",
            f"{df['requests'].sum():,.0f}"
        )

    else:
        col3.metric("Numeric Columns", len(numeric_cols))

    if "errors" in df.columns:

        col4.metric(
            "Total Errors",
            f"{df['errors'].sum():,.0f}"
        )

    else:
        col4.metric("Missing Values", int(df.isna().sum().sum()))

    st.divider()

    if (
        "requests" in df.columns
        and "errors" in df.columns
    ):

        total_requests = df["requests"].sum()
        total_errors = df["errors"].sum()

        if total_requests > 0:

            error_rate = (
                total_errors / total_requests
            ) * 100

            st.metric(
                "Overall Error Rate",
                f"{error_rate:.3f}%"
            )

    if "cost_usd" in df.columns:

        st.metric(
            "Total Recorded Cost",
            f"${df['cost_usd'].sum():,.2f}"
        )

    if "p95_ms" in df.columns:

        st.metric(
            "Median Service p95 Latency",
            f"{df['p95_ms'].median():.2f} ms"
        )

    st.divider()

    st.write("### Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.write("### Statistical Summary")

    st.dataframe(
        df.describe().T,
        use_container_width=True
    )

    if "service" in df.columns:

        st.write("### Records by Service")

        service_counts = (
            df["service"]
            .value_counts()
            .reset_index()
        )

        service_counts.columns = [
            "Service",
            "Records"
        ]

        fig = px.bar(
            service_counts,
            x="Service",
            y="Records",
            color="Service",
            title="Records per Service"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =====================================================
# ANALYTICS
# =====================================================

elif menu == "Analytics":

    st.subheader("📈 Advanced Analytics")

    if not numeric_cols:

        st.warning("No numeric columns available.")
        st.stop()

    target_col = st.selectbox(
        "Select Metric",
        numeric_cols
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            df,
            x=target_col,
            title=f"{target_col} Distribution",
            nbins=30
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.box(
            df,
            y=target_col,
            title=f"{target_col} Outlier Analysis"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if "service" in df.columns:

        service_data = (
            df.groupby("service", as_index=False)[target_col]
            .mean()
            .sort_values(target_col, ascending=False)
        )

        fig = px.bar(
            service_data,
            x="service",
            y=target_col,
            color="service",
            title=f"Average {target_col} by Service"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if date_col and df[date_col].notna().any():

        st.write("### Time Trend")

        trend_df = df.dropna(
            subset=[date_col, target_col]
        )

        if not trend_df.empty:

            fig = px.line(
                trend_df.sort_values(date_col),
                x=date_col,
                y=target_col,
                color="service" if "service" in df.columns else None,
                title=f"{target_col} Over Time"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    if (
        "requests" in df.columns
        and "errors" in df.columns
    ):

        service_error = (
            df.groupby("service", as_index=False)[
                ["requests", "errors"]
            ].sum()
        ) if "service" in df.columns else None

        if service_error is not None:

            service_error["error_rate"] = np.where(
                service_error["requests"] > 0,
                service_error["errors"]
                / service_error["requests"] * 100,
                np.nan
            )

            fig = px.bar(
                service_error,
                x="service",
                y="error_rate",
                title="Error Rate by Service (%)",
                color="service"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# =====================================================
# MODEL LAB
# =====================================================

elif menu == "Model Lab":

    st.subheader("🤖 Machine Learning Model Lab")

    if len(numeric_cols) < 2:

        st.warning(
            "At least two numeric columns are required."
        )
        st.stop()

    target_col = st.selectbox(
        "Select Target Column (y)",
        numeric_cols
    )

    available_features = [
        col for col in numeric_cols
        if col != target_col
    ]

    feature_cols = st.multiselect(
        "Select Feature Columns (X)",
        available_features,
        default=available_features[:2]
    )

    if not feature_cols:

        st.warning("Select at least one feature column.")
        st.stop()

    if st.button("Train Models", type="primary"):

        # Remove rows where target is unavailable.
        # Feature missing values are handled by the pipeline.
        model_df = df[
            feature_cols + [target_col]
        ].copy()

        model_df = model_df.replace(
            [np.inf, -np.inf],
            np.nan
        )

        model_df = model_df.dropna(
            subset=[target_col]
        )

        if len(model_df) < 10:

            st.error(
                "At least 10 valid records are required "
                "for model evaluation."
            )
            st.stop()

        X = model_df[feature_cols]
        y = model_df[target_col]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        results = []
        trained_models = {}

        # ---------------- LINEAR REGRESSION ----------------

        def evaluate_model(name, model, train_x, test_x):

            model.fit(train_x, y_train)

            predictions = model.predict(test_x)

            r2 = r2_score(
                y_test,
                predictions
            )

            mae = mean_absolute_error(
                y_test,
                predictions
            )

            rmse = np.sqrt(
                mean_squared_error(
                    y_test,
                    predictions
                )
            )

            results.append({
                "Model": name,
                "R2 Score": r2,
                "MAE": mae,
                "RMSE": rmse
            })

            trained_models[name] = model

        # Single feature linear regression
        linear_model = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("regressor", LinearRegression())
        ])

        evaluate_model(
            "Linear Regression",
            linear_model,
            X_train[[feature_cols[0]]],
            X_test[[feature_cols[0]]]
        )

        # Multiple linear regression
        if len(feature_cols) >= 2:

            multiple_model = Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("regressor", LinearRegression())
            ])

            evaluate_model(
                "Multiple Linear Regression",
                multiple_model,
                X_train,
                X_test
            )

        # Polynomial regression
        polynomial_model = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("polynomial", PolynomialFeatures(
                degree=2,
                include_bias=False
            )),
            ("scaler", StandardScaler()),
            ("regressor", LinearRegression())
        ])

        evaluate_model(
            "Polynomial Regression",
            polynomial_model,
            X_train[[feature_cols[0]]],
            X_test[[feature_cols[0]]]
        )

        result_df = pd.DataFrame(results)

        st.write("### Model Evaluation")

        st.dataframe(
            result_df,
            use_container_width=True,
            hide_index=True
        )

        # Choose best model by R2 score
        valid_results = result_df.dropna(
            subset=["R2 Score"]
        )

        if not valid_results.empty:

            best = valid_results.loc[
                valid_results["R2 Score"].idxmax()
            ]

            st.success(
                f"Best Model: {best['Model']}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "R2 Score",
                f"{best['R2 Score']:.4f}"
            )

            col2.metric(
                "MAE",
                f"{best['MAE']:.4f}"
            )

            col3.metric(
                "RMSE",
                f"{best['RMSE']:.4f}"
            )

            st.caption(
                "R2 can be negative when a model performs worse "
                "than predicting the test-set mean. "
                "The best R2 here is only the best among the tested models."
            )

            best_model = trained_models[best["Model"]]

            best_features = (
                [feature_cols[0]]
                if best["Model"] in [
                    "Linear Regression",
                    "Polynomial Regression"
                ]
                else feature_cols
            )

            predictions = best_model.predict(
                X_test[best_features]
            )

            comparison = pd.DataFrame({
                "Actual": y_test.values,
                "Predicted": predictions
            })

            st.write("### Actual vs Predicted")

            fig = px.scatter(
                comparison,
                x="Actual",
                y="Predicted",
                title="Actual vs Predicted Values"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning(
                "R2 could not be calculated for these models."
            )


# =====================================================
# FORECAST
# =====================================================

elif menu == "Forecast":

    st.subheader("🔮 Time Series Forecasting")

    if date_col is None:

        st.error(
            "Your dataset must contain a 'date' "
            "or 'transaction_date' column."
        )
        st.stop()

    if not numeric_cols:

        st.error("No numeric columns available for forecasting.")
        st.stop()

    metric_options = numeric_cols

    preferred_metric = (
        "requests"
        if "requests" in metric_options
        else metric_options[0]
    )

    selected_metric = st.selectbox(
        "Select Metric to Forecast",
        metric_options,
        index=metric_options.index(preferred_metric)
    )

    days = st.slider(
        "Days to Predict",
        min_value=1,
        max_value=30,
        value=7
    )

    st.caption(
        "Request counts, errors and costs are summed daily. "
        "p95 latency is represented by the median of service-level "
        "p95 measurements, not a mathematically combined global p95."
    )

    # Prepare daily data
    forecast_df = df.dropna(
        subset=[date_col, selected_metric]
    ).copy()

    forecast_df["forecast_date"] = (
        forecast_df[date_col].dt.normalize()
    )

    # Aggregate according to metric
    if selected_metric == "p95_ms":

        daily = (
            forecast_df.groupby("forecast_date")[selected_metric]
            .median()
            .reset_index()
        )

    else:

        daily = (
            forecast_df.groupby("forecast_date")[selected_metric]
            .sum()
            .reset_index()
        )

    daily = daily.sort_values(
        "forecast_date"
    ).reset_index(drop=True)

    if len(daily) < 3:

        st.error(
            "At least 3 different dates with valid measurements "
            "are required for forecasting."
        )
        st.stop()

    # Convert dates to relative day numbers
    start_date = daily["forecast_date"].min()

    daily["day_number"] = (
        daily["forecast_date"] - start_date
    ).dt.days

    X = daily[["day_number"]]
    y = daily[selected_metric]

    forecast_model = LinearRegression()

    forecast_model.fit(X, y)

    future_dates = pd.date_range(
        start=daily["forecast_date"].max()
        + pd.Timedelta(days=1),
        periods=days,
        freq="D"
    )

    future_day_numbers = (
        future_dates - start_date
    ).days

    future_X = pd.DataFrame({
        "day_number": future_day_numbers
    })

    predictions = forecast_model.predict(
        future_X
    )

    # These metrics cannot be negative
    if selected_metric in [
        "requests",
        "errors",
        "p95_ms",
        "cost_usd"
    ]:

        predictions = np.maximum(
            predictions,
            0
        )

    future_df = pd.DataFrame({
        "Date": future_dates,
        "Predicted Value": predictions
    })

    st.write("### Forecast Results")

    st.dataframe(
        future_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Plot actual and predicted data
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=daily["forecast_date"],
            y=daily[selected_metric],
            mode="lines+markers",
            name="Actual"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=future_df["Date"],
            y=future_df["Predicted Value"],
            mode="lines+markers",
            name="Predicted",
            line=dict(dash="dash")
        )
    )

    fig.update_layout(
        title=f"{selected_metric} Forecast",
        xaxis_title="Date",
        yaxis_title=selected_metric,
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "This is a basic linear-trend forecast. "
        "It does not account for seasonality, service-level differences "
        "or sudden infrastructure changes."
    )


# =====================================================
# APPLICATION FOOTER
# =====================================================

st.sidebar.divider()

st.sidebar.caption(
    "DATA SIGHT | Smart Analytics Platform"
)
=======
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
>>>>>>> origin/main
