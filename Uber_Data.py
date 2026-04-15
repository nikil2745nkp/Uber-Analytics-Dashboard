import os
import re
import pandas as pd
import streamlit as st
import plotly.express as px
from streamlit_option_menu import option_menu

# -----------------------------
# Session State Initialization
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "Login"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
FILE_NAME = "user.csv"
# -----------------------------
# Create CSV if not exists
# -----------------------------
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "First_name","Last_name","Email","Phone","Username","Password"
    ])
    df.to_csv(FILE_NAME, index=False)
def apply_css():
    st.markdown("""<style>
        /* Full app background */
        .stApp {
            background: linear-gradient(to left, #1c1c1c, #2a2a2a, #383838);color: white;}

        /* Input fields */
        input, .stTextInput>div>div>input {background-color: #2a2a2a !important;color: white !important;
        border-radius: 8px;}

        /* Buttons */
        .stButton>button {background-color: #4CAF50;color: white;border-radius: 8px;
                          padding: 8px 16px;border: none;}

        .stButton>button:hover {background-color: #45a049;}

        /* Form container */
        .stForm {background-color: rgba(255, 255, 255, 0.05);padding: 20px;border-radius: 12px;}

        /* Headers */
        h1, h2, h3 {color: white;text-align: center;}
        </style>""", unsafe_allow_html=True)

# -----------------------------
# SIGNUP PAGE
# -----------------------------
def signup_page():
    apply_css()

    with st.form("signup_form"):
        st.header("📃Sign Up")

        first_name = st.text_input("Enter First Name")
        last_name = st.text_input("Enter Last Name")
        email = st.text_input("Enter Email")
        phone = st.text_input("Enter Phone")
        username = st.text_input("Enter Username")
        password = st.text_input("Enter Password", type="password")
        repassword = st.text_input("Confirm Password", type="password")

        submit = st.form_submit_button("Register")

        if submit:
            df = pd.read_csv(FILE_NAME)

            if not all([first_name, last_name, email, phone, username, password, repassword]):
                st.error("Please fill all fields")

            elif not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
                st.error("Invalid email format")

            elif not re.match(r"^\d{10}$", phone):
                st.error("Phone must be 10 digits")

            elif password != repassword:
                st.error("Passwords do not match")

            elif not re.search(r"[A-Z]", password):
                st.error("Password must contain uppercase letter")

            elif not re.search(r"[a-z]", password):
                st.error("Password must contain lowercase letter")

            elif not re.search(r"[0-9]", password):
                st.error("Password must contain number")

            elif not re.search(r"[!@#$%^&*]", password):
                st.error("Password must contain special character")

            elif username in df["Username"].values:
                st.error("Username already exists")

            elif email in df["Email"].values:
                st.error("Email already registered")

            else:
                new_user = pd.DataFrame([{
                    "First_name": first_name,
                    "Last_name": last_name,
                    "Email": email,
                    "Phone": phone,
                    "Username": username,
                    "Password": password
                }])

                df = pd.concat([df, new_user], ignore_index=True)
                df.to_csv(FILE_NAME, index=False)

                st.success("User Registered Successfully")
                st.session_state.page = "Login"
                st.rerun()

    if st.button("Already have an account? Login"):
        st.session_state.page = "Login"
        st.rerun()
# -----------------------------
# LOGIN PAGE
# -----------------------------
def login_page():
    apply_css()

    st.title("🔐Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        df = pd.read_csv(FILE_NAME)
        user = df[(df["Username"] == username) & (df["Password"] == password)]

        if not user.empty:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.page = "Home"

            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    if st.button("New User? Register Here"):
        st.session_state.page = "Signup"
        st.rerun()
# -----------------------------
# HOME PAGE
# -----------------------------
def home_page():
    st.title(f"Welcome {st.session_state.username}")

    st.set_page_config(page_title="Uber Analytics Dashboard", layout="wide")

    # ------------------ CUSTOM CSS ------------------
    st.markdown("""
    <style>

    /* -------------------- GLOBAL APP -------------------- */
    .stApp {
        background: linear-gradient(to right, #1c1c1c, #2a2a2a, #383838);color: white;
        color: #ffffff;
        font-family: 'Segoe UI', sans-serif;
    }

    /* -------------------- TITLE -------------------- */
    .title-test {
        font-weight: 700;
        padding: 15px;
        border-radius: 12px;
        background: linear-gradient(to right, #1c1c1c, #2a2a2a, #383838);
        color: white;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.3);
    }

    /* -------------------- METRICS -------------------- */
    div[data-testid="stMetric"] {

        font-weight: 700;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
        background: rgba(255, 255, 255, 0.08);
        transition: 0.3s ease;
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255,255,255,0.1);
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px) scale(1.03);
        background: rgba(255, 255, 255, 0.18);
    }

    /* -------------------- BUTTONS -------------------- */
    .stButton button, .stDownloadButton button {
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white;
        border-radius: 10px;
        padding: 8px 18px;
        border: none;
        font-weight: bold;
        transition: 0.3s;
    }

    .stButton button:hover, .stDownloadButton button:hover {
        background: linear-gradient(90deg, #0072ff, #00c6ff);
        transform: scale(1.05);
    }

    /* -------------------- SIDEBAR -------------------- */
    section[data-testid="stSidebar"] {
        background: linear-gradient(to right, #1c1c1c, #2a2a2a, #383838);
        border-right: 1px solid rgba(255,255,255,0.1);
    }

    /* Sidebar text */
    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
    }

    /* -------------------- EXPANDER -------------------- */
    .streamlit-expanderHeader {
        font-size: 18px;
        font-weight: 600;
        color: #00c6ff;
    }

    /* -------------------- TABLE -------------------- */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
    }

    /* -------------------- SLIDER -------------------- */
    .stSlider > div {
        color: #00c6ff;
    }

    /* -------------------- SCROLLBAR -------------------- */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-thumb {
        background: #00c6ff;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-track {
        background: #1c1c1c;
    }

    /* -------------------- CARDS / CONTAINERS -------------------- */
    section.main > div {
        animation: fadeIn 0.5s ease-in-out;
    }

    /* -------------------- ANIMATION -------------------- */
    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(10px);}
        to {opacity: 1; transform: translateY(0);}
    }

    </style>
    """, unsafe_allow_html=True)

    # ------------------ LOAD DATA ------------------
    def load_data():
        df = pd.read_csv("Uber data set.csv")
        df["Date"] = pd.to_datetime(df["Date"])
        df['Time'] = pd.to_datetime(df['Time'])
        return df
    df = load_data()


    # ------------------ SIDEBAR ------------------
    with st.sidebar:
        selected = option_menu(
            "Uber Analytics",
            ["DataSet", "Overview", "Ride Analytics", "Data Assistant","Distance Tracker","Logout"],
            icons=["table", "bar-chart", "graph-up", "robot","search","box-arrow-right"],
            menu_icon="car-front",
            default_index=0
        )

    # ===================== DATASET PAGE =====================
    if selected == "DataSet":

        html_title = """<center><h1 class="title-test">🚕 Uber Ride Analytics Dashboard</h1></center>"""
        st.markdown(html_title, unsafe_allow_html=True)

        st.divider()

        # -------- Data Info --------
        with st.expander("📊 Dataset Overview & Statistics", expanded=False):
            c1, c2 = st.columns([3, 7])
            c1.write(df.dtypes)
            c2.write(df.describe())

        # -------- Metrics --------
        c3, c4, c5, c6 = st.columns(4)
        c3.metric("Total Rows", df.shape[0])
        c4.metric("Total Columns", df.shape[1])
        c5.metric("Missing Values", df.isna().sum().sum())

        # -------- Column Selection --------
        with st.container(border=True):
            st.subheader("📌 Select Columns")
            selected_col = st.multiselect("Select Columns", df.columns, default=df.columns)
            filtered_df = df[selected_col]

        # -------- Column Search --------
        with st.container(border=True):
            st.subheader("🔍 Search Single Column Data")
            search_col = st.selectbox("Select Column", filtered_df.columns)

            column_values = filtered_df[search_col].dropna().unique()
            search_val_col = st.selectbox("Select Value", column_values)

            if search_val_col:
                filtered_df = filtered_df[
                    filtered_df[search_col].astype(str).str.contains(str(search_val_col), case=False)
                ]

            with st.expander("📄 GET DATA"):
                st.dataframe(filtered_df, use_container_width=True)
        st.write("")
        # -------- Global Search --------
        search_val = st.text_input("🔎 Search Entire Row")

        if search_val:
            filtered_df = filtered_df[
                filtered_df.astype(str).apply(
                    lambda row: row.str.contains(search_val, case=False).any(), axis=1
                )]
        st.divider()

        st.subheader("📊 Filter Summary")
        c6.metric("Filtered Rows", filtered_df.shape[0])

        # -------- Row Limit --------
        total_row = len(df)
        row_limit = st.slider("Rows to Display", 0, total_row, 10)

        # -------- Table Display --------
        if filtered_df.empty:
            st.warning("No data found")
        else:
            with st.expander("📋 Filtered Data"):
                st.dataframe(filtered_df.head(row_limit), use_container_width=True)
        st.divider()
        # -------- Download --------
        st.subheader("⬇️ Download Data")
        csv = filtered_df.to_csv(index=False).encode("utf-8")
        st.download_button("Download Filtered Data", csv, "Filtered_Data.csv", "text/csv")

    # ---------------------------------OVERVIEW------------------------------------
    if selected == "Overview":
        st.header("📈 Ride Overview Dashboard")
        st.divider()

        # Top Metrics
        c1, c2 = st.columns(2)
        c1.metric("🚕 Total Ride", len(df), border=True)
        c2.metric("💰 Revenue", df["Booking Value"].sum(), border=True)

        st.divider()

        # Business Unit Performance
        st.subheader("Business Unit Performance Metrics")

        bu_matrix = df.groupby("Vehicle Type").agg(
            Total_Booking=("Booking ID", "count"),
            Revenue_Generated=("Booking Value", "sum"),
            Avg_Distance=("Ride Distance", "mean"),
            Avg_Rating=("Driver Ratings", "mean")
        )

        total_revenue = df["Booking Value"].sum()

        bu_matrix["Revenue Share%"] = (
            (bu_matrix["Revenue_Generated"] / total_revenue * 100)
            if total_revenue > 0 else 0
        )

        st.dataframe(
            bu_matrix.style.format({
                "Revenue_Generated": "${:,.2f}",
                "Avg_Distance": "{:,.2f} km",
                "Avg_Rating": "{:,.1f}",
                "Revenue Share%": "{:,.1f}%"
            }).background_gradient(subset=["Revenue_Generated"], cmap="YlOrRd")
        )

        st.divider()

        # Operational Efficiency
        st.header("Operational Efficiency")

        col_eff, col_can = st.columns([6, 4])

        with col_eff.container(border=True):
            st.subheader("Average Turn Around Time (Minutes)")

            eff_df = df.groupby("Vehicle Type")[["Avg VTAT", "Avg CTAT"]].mean()

            st.dataframe(
                eff_df.style
                .highlight_max(axis=0, color="#2bfb6b")
                .highlight_min(axis=0, color="#fb352b"),
                use_container_width=True
            )

        total_rides = len(df)

        with col_can.container(border=True):
            st.subheader("Cancellation Audit")

            status_count = df["Booking Status"].value_counts().to_frame(name="Count")
            status_count["Share %"] = (status_count["Count"] / total_rides * 100)

            st.dataframe(status_count, use_container_width=True)

        st.divider()

        # Financial Analysis
        st.header("Financial Deep Dive")

        with st.container(border=True):
            pay_col, reason_col = st.columns([4, 6])

            with pay_col:
                st.markdown("*** Payment Method Distribution ***")
                pay_summary = df["Payment Method"].value_counts(normalize=True)
                st.dataframe(pay_summary)

            with reason_col:
                st.markdown("*** Cancellation Reason ***")

                cancel_reason = pd.concat([
                    df["Reason for cancelling by Customer"].dropna(),
                    df["Driver Cancellation Reason"].dropna()
                ])

                cancel_reason.name = "Cancellation Reason"
                count = cancel_reason.value_counts()

                st.dataframe(count)

        st.write("")

        # Data Quality
        with st.expander("Data Quality & Audit logs"):
            audit1, audit2 = st.columns(2)

            audit1.write(f"Duplicate Records: {df.duplicated().sum()}")
            audit2.write(f"Missing Value: {df['Booking Status'].isna().sum()}")

            st.info("Missing Booking Values are expected for cancellation and no driver acceptance")
            st.success("Executive Overview are generated from operation dataset")

            st.title("Uber Operations")
            st.markdown("---")

            # Strategic KPI Layer
            completed_rides = df[df["Booking Status"] == "Completed"]

            total_revenue = completed_rides["Booking Value"].sum()
            avg_distance = completed_rides["Ride Distance"].mean()
            success_rate = (len(completed_rides) / total_rides * 100) if total_rides > 0 else 0
            avg_rating = completed_rides["Customer Rating"].dropna().mean()

            kpi1, kpi2, kpi3, kpi4 = st.columns([3, 2, 3, 2])

            kpi1.metric("Gross Total Revenue", f"{total_revenue:,.0f}", "target: %1.2M", border=True)
            kpi2.metric("Average Distance", f"{avg_distance:,.1f}", border=True)
            kpi3.metric("Fullfillment Rate", f"{success_rate:,.2f}", "-2.4% v/s Last Month", "red", border=True)
            kpi4.metric("Avg Customer Rating", f"{avg_rating:,.1f}", border=True)

        st.markdown("---")

        # Dataset View
        with st.container(border=True):
            select_box = st.checkbox("DATA SET")

            if select_box:
                st.write(df)

            st.subheader("Filtered Data By DataType")

            option = st.selectbox("Select Value", ["Int", "Float"])

            if option == "Int":
                int_data = df.select_dtypes(include="int")
                st.write(int_data)

            elif option == "Float":
                float_data = df.select_dtypes(include="float")
                st.write(float_data)
    if selected == "Ride Analytics":
        st.header("⚡ Advance Ride Intellugence Dashboard")
        st.markdown("---")

        completed = df[df["Booking Status"] == "Completed"]

        chart1, chart2 = st.columns(2)
        with chart1.container(border=True):
            bar_chart = df["Vehicle Type"].value_counts().reset_index(name="Total Booking")
            fig1 = px.bar(bar_chart,
                          x="Vehicle Type",
                          y="Total Booking",
                          color="Vehicle Type",
                          title="Ride Demand Distribution by Vehicle Type", )
            st.plotly_chart(fig1)

        with chart2.container(border=True):
            pie_chart = df["Payment Method"].value_counts().reset_index(name="Usage")
            fig2 = px.pie(pie_chart, values="Usage",
                          names="Payment Method", title="Payment Method Usage")
            st.plotly_chart(fig2, use_container_width=True)
        with st.container(border=True):
            barh_chart = df.groupby("Vehicle Type")["Booking Value"].sum().reset_index()
            fig3 = px.bar(barh_chart,
                          x="Booking Value",
                          y="Vehicle Type",
                          color="Vehicle Type",
                          orientation="h", title="Revenue by Vehicle Type")
            st.plotly_chart(fig3)

        with st.container(border=True):
            st.subheader("Revenue Hierarchy")
            fig4 = px.sunburst(completed, path=["Vehicle Type", "Payment Method"],
                               values="Booking Value",
                               color="Booking Value",
                               color_continuous_scale="turbo")
            fig4.update_layout(height=500)
            st.plotly_chart(fig4)

        chart5, chart6 = st.columns([5, 5])
        with chart5.container(border=True):
            donut_chart = df["Booking Status"].value_counts().reset_index(name="Ride Count")
            fig5 = px.pie(donut_chart,
                          values="Ride Count",
                          names="Booking Status",
                          hole=0.5, title="Booking Status Distribution")
            st.plotly_chart(fig5, use_container_width=True)

        with chart6.container(border=True):
            bar_chart = df.groupby("Vehicle Type")["Ride Distance"].mean().reset_index()
            fig6 = px.bar(bar_chart,
                          x="Vehicle Type",
                          y="Ride Distance",
                          color="Vehicle Type",
                          title="Average Distance by Vehicle Type")
            st.plotly_chart(fig6)
        with st.container(border=True):
            fig6 = px.scatter(df, x="Ride Distance", y="Booking Value", color="Vehicle Type",
                              title="Ride Distance vs Booking Value")
            st.plotly_chart(fig6, use_container_width=True)

        chart7, chart8 = st.columns([6, 4])
        with chart7.container(border=True):
            cancel_reason = pd.concat([df["Reason for cancelling by Customer"],
                                       df["Driver Cancellation Reason"]])
            barh_chart = cancel_reason.value_counts()
            colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
                      "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22"]

            fig7 = px.bar(barh_chart, y=barh_chart.index, x=barh_chart.values,
                          orientation='h', title="Cancellation Reasons Distribution",
                          color=colors)
            st.plotly_chart(fig7)

        with chart8.container(border=True):
            fi8 = px.histogram(df, x="Customer Rating", nbins=10, title="Customer Rating Distribution")
            st.plotly_chart(fi8)

        with st.container(border=True):
            st.subheader("Revenue Distribution")
            fig9 = px.treemap(completed, path=["Vehicle Type", "Payment Method"],
                              values="Booking Value",
                              color="Booking Value",
                              color_continuous_scale="delta")
            fig9.update_layout(margin=dict(t=20, l=0, r=0, b=0), height=420)
            st.plotly_chart(fig9)

        with st.container(border=True):
            # box charts
            st.subheader("Customer Rating Spread")
            fig10 = px.box(completed, x="Vehicle Type", y="Customer Rating", color="Vehicle Type")
            fig10.update_layout(showlegend=True, height=420)
            st.plotly_chart(fig10)

        with st.container(border=True):
            fig11 = px.histogram(df, x="Booking Value", nbins=10, title="Booking Value Distribution",
                                 color_discrete_sequence=["yellowgreen"], )
            st.plotly_chart(fig11)

        with st.container(border=True):
            # sankey diagram
            st.subheader("Ride Flow Analysis")
            flow = df.groupby(["Vehicle Type", "Booking Status"]).size().reset_index(name="Count")
            # st.dataframe(flow)
            source_label = flow["Vehicle Type"].unique().tolist()
            target_label = flow["Booking Status"].unique().tolist()

            labels = source_label + target_label

            source = flow["Vehicle Type"].apply(
                lambda x: labels.index(x))

            target = flow["Booking Status"].apply(
                lambda x: labels.index(x))

            value = flow["Count"].tolist()

            import plotly.graph_objects as go

            fig12 = go.Figure(data=[go.Sankey(
                node=dict(
                    pad=15,
                    thickness=20,
                    line=dict(color="blue", width=0.5), label=labels),

                link=dict(source=source,
                          target=target,
                          value=value)
            )])
            st.plotly_chart(fig12)

    if selected == "Data Assistant":
        st.title("🤖 Data Assistant")
        st.divider()

        st.write("Ask questions about the dataset and receive instant visual insights.")
        user_question = st.text_input("Ask Me Question")

        if user_question:
            q = user_question.lower().strip()

            completed = df[df["Booking Status"] == 'Completed']

            # TOTAL RIDES
            if any(word in q for word in ["total rides", "rides", "total"]):
                total = len(df)
                st.success(f"🚕 Total Rides in Dataset: {total}")

                status = df["Booking Status"].value_counts()

                fig = px.bar(
                    x=status.index,
                    y=status.values,
                    labels={"x": "Booking Status", "y": "Ride Count"},
                    title="Ride Distribution by Status"
                )
                st.plotly_chart(fig, use_container_width=True)

            # REVENUE ANALYSIS
            elif "revenue" in q or "earning" in q:
                if not completed.empty:
                    revenue = completed.groupby("Vehicle Type")["Booking Value"].sum()
                    st.success(f"💰 Total Revenue: ₹ {revenue.sum():,.2f}")

                    fig = px.bar(
                        x=revenue.index,
                        y=revenue.values,
                        title="Revenue by Vehicle Type",
                        labels={"x": "Vehicle Type", "y": "Revenue"}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("No completed rides found.")

            # VEHICLE ANALYSIS
            elif "vehicle" in q:
                vehicle = df["Vehicle Type"].value_counts()
                st.success(f"🚗 Most Used Vehicle: {vehicle.idxmax()}")

                fig = px.pie(
                    names=vehicle.index,
                    values=vehicle.values,
                    title="Vehicle Usage Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)

            # PAYMENT ANALYSIS
            elif "payment" in q:
                payment = completed["Payment Method"].value_counts()

                fig = px.pie(
                    names=payment.index,
                    values=payment.values,
                    title="Payment Method Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)

            # CANCELLATION
            elif "cancel" in q or "cancellation" in q:
                cancel = df["Booking Status"].value_counts()

                fig = px.bar(
                    x=cancel.index,
                    y=cancel.values,
                    title="Ride Status Distribution",
                    labels={"x": "Status", "y": "Ride Count"}
                )
                st.plotly_chart(fig, use_container_width=True)

            # RATING
            elif "rating" in q:
                if not completed.empty:
                    fig = px.histogram(
                        completed,
                        x="Customer Rating",
                        nbins=10,
                        title="Customer Rating Distribution"
                    )
                    st.plotly_chart(fig, use_container_width=True)

                    avg_rating = completed["Customer Rating"].mean()
                    st.success(f"⭐ Average Rating: {avg_rating:.1f}")
                else:
                    st.warning("No rating data available.")

            # DISTANCE ANALYSIS
            elif "distance" in q:
                fig = px.scatter(
                    completed,
                    x="Ride Distance",
                    y="Booking Value",
                    color="Vehicle Type",
                    title="Ride Distance vs Booking Value"
                )
                st.plotly_chart(fig, use_container_width=True)

            # UNKNOWN QUERY
            else:
                st.warning(
                    "❓ Question not recognized.\n\nTry: total rides, revenue, vehicle, payment, cancellation, rating, distance"
                )
                st.divider()

    if selected == "Distance Tracker":
        import urllib.parse
        html_title = """<center><h1 class="title-test">📍 Smart Ride Finder </h1></center>"""
        st.markdown(html_title, unsafe_allow_html=True)

        st.divider()

        col1, col2 = st.columns(2)

        with col1.container(border=True, width=300):
            pickup = st.text_input("📍 Pickup Location", placeholder="Pickup Location")
        with col2.container(border=True, width=300):
            drop = st.text_input("🏁 Drop Location", placeholder="Drop Location")

        if pickup and drop:

            st.markdown(f"### 📍 Route: **{pickup} ➝ {drop}**")

            # Encode locations for URL
            pickup_enc = urllib.parse.quote(pickup)
            drop_enc = urllib.parse.quote(drop)

            map_url = (f"https://maps.google.com/maps?q={pickup_enc}+to+{drop_enc}&output=embed")
            st.components.v1.iframe(map_url, height=600)

        else:
            st.info("👉 Please enter both pickup and drop locations 🚗")

    if selected == "Logout" :
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.page = "Login"
        st.rerun()
# -----------------------------
# PAGE NAVIGATION
# -----------------------------
if st.session_state.page == "Signup":
    signup_page()
elif st.session_state.page == "Login":
    login_page()
elif st.session_state.page == "Home":
    if st.session_state.logged_in:
        home_page()
    else:
        st.session_state.page = "Login"
        st.rerun()
