
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent
FILE_NAME = BASE_DIR / "expenses.csv"
BUDGET_FILE = BASE_DIR / "budget.txt"

st.set_page_config(
    page_title="The Little Ledger",
    page_icon="🌷",
    layout="wide"
)

# ---------- AESTHETIC STYLING ----------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
.stApp {
    background: #F5F1E9;
    color: #000000 !important;
    font-family: 'DM Sans', sans-serif;
}

.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp div {
    color: #222222;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stDateInput input,
.stTextArea textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

[data-testid="stDataFrame"] {
    color: #000000 !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #000000 !important;
}

h1 {
    font-size: 43px !important;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #E8E6DA;
    border-right: 1px solid #D9D3C7;
}

[data-testid="stSidebar"] h1 {
    font-size: 29px !important;
}

[data-testid="stMetric"] {
    background: #FFFCF6;
    border: 1px solid #E6DED1;
    padding: 23px;
    border-radius: 18px;
    box-shadow: 0 4px 14px rgba(85,78,70,0.04);
}

[data-testid="stMetricLabel"] {
    color: #898577;
}

[data-testid="stMetricValue"] {
    color: #65775C;
    font-family: 'Playfair Display', serif;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #849477;
    color: black;
    border: none;
    border-radius: 12px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #65775C;
    color: black;
    border: none;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stDateInput input {
    background: #FFFCF6 !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
    border-radius: 10px;
}

/* Date picker styling */
[data-testid="stDateInput"] input {
    background-color: #FFFCF6 !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
    border: 1px solid #D9D3C7 !important;
}

div[data-testid="stDataFrame"] {
    background: #FFFCF6;
    border-radius: 15px;
    overflow: hidden;
}

hr {
    border-color: #DED8CC;
}

div[data-testid="stAlert"] {
    border-radius: 14px;
}

.stCaption {
    color: #898577;
}
/* GLOBAL LIGHT THEME */
.stApp {
    background-color: #F5F1E9 !important;
    color: #222222 !important;
    color-scheme: light !important;
}

/* ALL INPUT FIELDS */
.stApp input,
.stApp textarea {
    background-color: #FFFCF6 !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
    border-color: #D9D3C7 !important;
}

/* DATE INPUT */
[data-testid="stDateInput"],
[data-testid="stDateInput"] div[data-baseweb="input"] {
    background-color: #FFFCF6 !important;
    color: #222222 !important;
    color-scheme: light !important;
}

[data-testid="stDateInput"] input {
    background-color: #FFFCF6 !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
}

/* DROPDOWN */
[data-baseweb="select"] > div {
    background-color: #FFFCF6 !important;
    color: #222222 !important;
}

[data-baseweb="select"] * {
    color: #222222 !important;
}

/* LABELS */
.stApp label {
    color: #222222 !important;
}

/* BUTTONS */
.stButton button,
.stFormSubmitButton button {
    color: #222222 !important;
}

/* METRICS */
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #222222 !important;
}
/* DATE FIELD - FINAL FIX */

[data-testid="stDateInput"] {
    color-scheme: light !important;
}

[data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stDateInput"] [data-baseweb="base-input"] {
    background: #FFFCF6 !important;
    border: 1px solid #D9D3C7 !important;
}

[data-testid="stDateInput"] input {
    background: transparent !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
    caret-color: #222222 !important;
}

[data-testid="stDateInput"] button {
    background: #FFFCF6 !important;
    color: #222222 !important;
}
</style>
/* FIX: STREAMLIT MESSAGE BOXES */
[data-testid="stAlert"] {
    background-color: #E8E6DA !important;
    color: #222222 !important;
    border: 1px solid #D9D3C7 !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
}

/* FIX: SUCCESS AND INFO MESSAGES */
.stAlert {
    background-color: #E8E6DA !important;
    color: #222222 !important;
}

/* FIX: PROGRESS BAR */
[data-testid="stProgress"] > div {
    background-color: #E8E6DA !important;
}

[data-testid="stProgress"] div[role="progressbar"] {
    background-color: #849477 !important;
}
""", unsafe_allow_html=True)


# ---------- DATA MANAGEMENT ----------

def create_file():
    if not FILE_NAME.exists():
        pd.DataFrame(
            columns=["Date", "Category", "Description", "Amount"]
        ).to_csv(FILE_NAME, index=False)


def load_expenses():
    create_file()
    df = pd.read_csv(FILE_NAME)

    if not df.empty:
        df["Amount"] = pd.to_numeric(
            df["Amount"], errors="coerce"
        ).fillna(0)

    return df


def save_expenses(df):
    df.to_csv(FILE_NAME, index=False)


def load_budget():
    if BUDGET_FILE.exists():
        try:
            return float(BUDGET_FILE.read_text().strip())
        except ValueError:
            return 3000.0
    return 3000.0


def save_budget(budget):
    BUDGET_FILE.write_text(str(budget))


df = load_expenses()
budget = load_budget()

# ---------- SIDEBAR ----------

with st.sidebar:
    st.markdown("# 🌷 The Little Ledger")
    st.caption("A little space for mindful spending.")
    st.divider()

    page = st.radio(
        "YOUR SPACE",
        [
            "Overview",
            "Add an expense",
            "Transactions",
            "My budget"
        ]
    )

    st.divider()
    st.markdown("♡  Spend thoughtfully.")
    st.caption("Made for student life.")


# ---------- OVERVIEW ----------

if page == "Overview":

    st.caption("YOUR PERSONAL FINANCE JOURNAL  /  01")
    st.title("A softer way to track money. 🌿")
    st.write("Little expenses add up. Let's keep track of them.")

    if not df.empty:
        df["Parsed_Date"] = pd.to_datetime(
            df["Date"], dayfirst=True, errors="coerce"
        )

        valid_dates = df["Parsed_Date"].dropna()

        if not valid_dates.empty:
            months = sorted(
                valid_dates.dt.strftime("%Y-%m").unique(),
                reverse=True
            )

            selected_month = st.selectbox(
                "Choose your month",
                months
            )

            month_df = df[
                df["Parsed_Date"].dt.strftime("%Y-%m")
                == selected_month
            ].copy()
        else:
            month_df = df.copy()

    else:
        month_df = df.copy()

    total = month_df["Amount"].sum()
    remaining = budget - total

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("♡ Total spent", f"₹{total:,.0f}")
    col2.metric("✿ Monthly budget", f"₹{budget:,.0f}")
    col3.metric("🌱 Money left", f"₹{remaining:,.0f}")

    st.divider()

    left, right = st.columns([1.3, 1])

    with left:
        st.subheader("Your spending story")

        if not month_df.empty:
            category_data = (
                month_df.groupby("Category")["Amount"]
                .sum()
                .reset_index()
            )

            fig = px.pie(
                category_data,
                names="Category",
                values="Amount",
                hole=0.65,
                color_discrete_sequence=[
                    "#A9B99B",
                    "#D9B4A7",
                    "#D8C9A8",
                    "#A6B8C3",
                    "#B8A9C9",
                    "#C4BDAA"
                ]
            )

            fig.update_layout(
                paper_bgcolor="#FFFCF6",
                plot_bgcolor="#FFFCF6",
                font_color="#554E46",
                margin=dict(t=20, b=20, l=15, r=15),
                legend=dict(orientation="h", y=-0.15)
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("Your spending story starts with your first expense 🌷")

    with right:
        st.subheader("A little budget check")

        if budget > 0:
            progress = min(max(total / budget, 0), 1)
        else:
            progress = 0

        st.progress(progress)

        if remaining >= 0:
            st.success(f"You have ₹{remaining:,.2f} left to spend.")
        else:
            st.warning(
                f"You are ₹{abs(remaining):,.2f} over budget."
            )

        st.markdown("#### A gentle reminder")
        st.markdown(
            "Small savings today can become something lovely tomorrow. ♡"
        )

    st.divider()

    st.subheader("Recently recorded")

    if not month_df.empty:
        display_df = month_df.drop(
            columns=["Parsed_Date"], errors="ignore"
        )
        st.dataframe(
            display_df.tail(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.caption("No transactions to show yet.")


# ---------- ADD EXPENSE ----------

elif page == "Add an expense":

    st.caption("YOUR PERSONAL FINANCE JOURNAL  /  02")
    st.title("Add a little expense. ✿")
    st.write("Every little detail counts.")

    with st.form("expense_form"):

        date = st.date_input(
            "When did you spend?",
            value=datetime.today()
        )

        category = st.selectbox(
            "What was it for?",
            [
                "Food",
                "Travel",
                "Books",
                "Shopping",
                "College",
                "Other"
            ]
        )

        description = st.text_input(
            "Give it a name",
            placeholder="e.g. Coffee with friends"
        )

        amount = st.number_input(
            "How much? (₹)",
            min_value=0.0,
            step=10.0
        )

        submitted = st.form_submit_button(
            "Save my expense ♡"
        )

        if submitted:

            if not description.strip():
                st.error("Please enter a description.")

            elif amount <= 0:
                st.error("Amount must be greater than zero.")

            else:
                new_expense = pd.DataFrame([{
                    "Date": date.strftime("%d-%m-%Y"),
                    "Category": category,
                    "Description": description,
                    "Amount": amount
                }])

                updated = pd.concat(
                    [df, new_expense],
                    ignore_index=True
                )

                save_expenses(updated)
                st.success("Your expense has been saved! 🌷")
                st.rerun()


# ---------- TRANSACTIONS ----------

elif page == "Transactions":

    st.caption("YOUR PERSONAL FINANCE JOURNAL  /  03")
    st.title("Your little money diary. ♡")

    if df.empty:
        st.info("Your diary is empty. Add your first expense!")

    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()
        st.subheader("Remove an entry")

        selected = st.selectbox(
            "Choose a transaction",
            df.index.tolist(),
            format_func=lambda i: (
                f"{df.loc[i, 'Date']} · "
                f"{df.loc[i, 'Description']} · "
                f"₹{df.loc[i, 'Amount']:.2f}"
            )
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this transaction."
        )

        if st.button("Remove transaction"):
            if confirm:
                updated = df.drop(index=selected).reset_index(drop=True)
                save_expenses(updated)
                st.success("Transaction removed.")
                st.rerun()
            else:
                st.warning("Please confirm before deleting.")


# ---------- BUDGET ----------

elif page == "My budget":

    st.caption("YOUR PERSONAL FINANCE JOURNAL  /  04")
    st.title("Your monthly intentions. 🌱")
    st.write("Give your money a little direction.")

    current_budget = load_budget()

    with st.form("budget_form"):

        new_budget = st.number_input(
            "My monthly budget (₹)",
            min_value=1.0,
            value=float(current_budget),
            step=100.0
        )

        submitted = st.form_submit_button(
            "Save my budget ♡"
        )

        if submitted:
            save_budget(new_budget)
            st.success("Your new budget is saved!")
            st.rerun()

    total = df["Amount"].sum() if not df.empty else 0
    remaining = current_budget - total

    st.divider()
    st.subheader("Your budget at a glance")

    c1, c2 = st.columns(2)
    c1.metric("Budget", f"₹{current_budget:,.2f}")
    c2.metric("Total recorded", f"₹{total:,.2f}")

    if current_budget > 0:
        st.progress(min(max(total / current_budget, 0), 1))

    if remaining >= 0:
        st.success(f"₹{remaining:,.2f} remaining. You're doing well! ♡")
    else:
        st.warning(f"Over budget by ₹{abs(remaining):,.2f}.")
