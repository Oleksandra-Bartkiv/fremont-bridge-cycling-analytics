import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Fremont Bridge Bicycle Dashboard",
    layout="wide"
)

# Load cleaned dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "fremont_cleaned_data.csv"
df = pd.read_csv(DATA_PATH)

# Convert date column back to datetime
df["date"] = pd.to_datetime(df["date"])

st.title("Fremont Bridge Bicycle Dashboard")

st.write(
    "Explore bicycle traffic patterns on the Fremont Bridge in Seattle. "
    "Use the interactive filters to identify peak hours, compare weekday and weekend traffic, "
    "and explore monthly and seasonal patterns."
)

# Sidebar filters
st.sidebar.header("Filters")

# Initialise filter values
if "year_filter" not in st.session_state:
    st.session_state["year_filter"] = (
    int(df["year"].min()),
    int(df["year"].max())
)

if "season_filter" not in st.session_state:
    st.session_state["season_filter"] = ["Winter", "Spring", "Summer", "Autumn"]

if "day_type_filter" not in st.session_state:
    st.session_state["day_type_filter"] = ["Weekday", "Weekend"]

# Reset all filters to default values
def reset_filters():
    st.session_state["year_filter"] = (
    int(df["year"].min()),
    int(df["year"].max())
)
    st.session_state["season_filter"] = ["Winter", "Spring", "Summer", "Autumn"]
    st.session_state["day_type_filter"] = ["Weekday", "Weekend"]

st.sidebar.button("Reset Filters", on_click=reset_filters)

selected_years = st.sidebar.slider(
    "Select year range",
    min_value=int(df["year"].min()),
    max_value=int(df["year"].max()),
    step=1,
    key="year_filter"
)

selected_seasons = st.sidebar.multiselect(
    "Select season",
    options=["Winter", "Spring", "Summer", "Autumn"],
    key="season_filter"
)

selected_day_types = st.sidebar.multiselect(
    "Select day type",
    options=["Weekday", "Weekend"],
    key="day_type_filter"
)

filtered_df = df[
    (df["year"].between(selected_years[0], selected_years[1])) &
    (df["season"].isin(selected_seasons)) &
    (df["day_type"].isin(selected_day_types))
]

# Check if the filtered dataset is empty
if filtered_df.empty:
    st.warning("No data available for the selected filters. Please adjust your selections.")
    st.stop()

# KPI cards
total_cyclists = int(filtered_df["total"].sum())
average_cyclists = filtered_df["total"].mean()

hourly_summary = filtered_df.groupby("hour")["total"].mean().reset_index()
busiest_hour = hourly_summary.sort_values("total", ascending=False).iloc[0]["hour"]

season_summary = filtered_df.groupby("season")["total"].mean().reset_index()
busiest_season = season_summary.sort_values("total", ascending=False).iloc[0]["season"]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Bicycle Crossings", f"{total_cyclists:,.0f}")
col2.metric("Average Hourly Crossings", f"{average_cyclists:.1f}")
col3.metric("Peak Hour", f"{int(busiest_hour):02d}:00")
col4.metric("Busiest Season", busiest_season)

st.divider()

# Dashboard chart layout
chart_col1, chart_col2 = st.columns(2)
chart_col3, chart_col4 = st.columns(2)

# Chart 1: hourly pattern
chart_col1.subheader("Average Bicycle Traffic by Hour")

fig_hour = px.line(
    hourly_summary,
    x="hour",
    y="total",
    markers=True,
    labels={
        "hour": "Hour of Day",
        "total": "Average Hourly Bicycle Crossings"
    }
)

fig_hour.update_layout(
    xaxis=dict(
        tickmode="array",
        tickvals=[0, 3, 6, 9, 12, 15, 18, 21, 23],
        ticktext=["00:00", "03:00", "06:00", "09:00",
                  "12:00", "15:00", "18:00", "21:00", "23:00"],
        range=[-0.5, 23.5]
    )
)
chart_col1.plotly_chart(fig_hour, use_container_width=True)

# Chart 2: weekday vs weekend
chart_col2.subheader("Weekday vs Weekend Bicycle Traffic")

day_type_summary = filtered_df.groupby("day_type")["total"].mean().reset_index()

fig_day_type = px.bar(
    day_type_summary,
    x="day_type",
    y="total",
    color="day_type",
    labels={
        "day_type": "Day Type",
        "total": "Average Hourly Bicycle Crossings"
    }
)

fig_day_type.update_layout(showlegend=False)
                          
fig_day_type.update_traces(
    texttemplate="%{y:.1f}",
    textposition="outside",
    cliponaxis=False
)

chart_col2.plotly_chart(fig_day_type, use_container_width=True)

# Chart 3: monthly pattern
chart_col3.subheader("Monthly Bicycle Traffic Pattern")

month_order = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

monthly_summary = filtered_df.groupby("month_name")["total"].mean().reset_index()
monthly_summary["month_name"] = pd.Categorical(
    monthly_summary["month_name"],
    categories=month_order,
    ordered=True
)
monthly_summary = monthly_summary.sort_values("month_name")

fig_month = px.bar(
    monthly_summary,
    x="month_name",
    y="total",
    labels={
        "month_name": "Month",
        "total": "Average Hourly Bicycle Crossings"
    }
)

chart_col3.plotly_chart(fig_month, use_container_width=True)

# Chart 4: sidewalk comparison
chart_col4.subheader("East and West Sidewalk Comparison")

sidewalk_summary = pd.DataFrame({
    "sidewalk": ["West Sidewalk", "East Sidewalk"],
    "average_cyclists": [
        filtered_df["west_sidewalk"].mean(),
        filtered_df["east_sidewalk"].mean()
    ]
})

fig_sidewalk = px.bar(
    sidewalk_summary,
    x="sidewalk",
    y="average_cyclists",
    color="sidewalk",
    labels={
        "sidewalk": "Sidewalk",
        "average_cyclists": "Average Hourly Bicycle Crossings"
    }
)

fig_sidewalk.update_layout(showlegend=False)

fig_sidewalk.update_traces(
    texttemplate="%{y:.1f}",
    textposition="outside",
    cliponaxis=False
)

chart_col4.plotly_chart(fig_sidewalk, use_container_width=True)

# Chart 5: annual bicycle traffic trend
st.subheader("Annual Bicycle Traffic Trend")

annual_data = filtered_df[
    filtered_df["year"].between(2013, 2024)
]

st.caption(
    "Partial calendar years (2012 and 2025) are excluded. "
    "Results reflect the selected filters."
)

if annual_data.empty:
    st.info("No data from full calendar years is available for the selected filters.")

else:
    annual_summary = (
        annual_data.groupby("year")["total"]
        .mean()
        .reset_index()
    )

    fig_annual = px.line(
        annual_summary,
        x="year",
        y="total",
        markers=True,
        labels={
            "year": "Year",
            "total": "Average Hourly Bicycle Crossings"
        }
    )

    fig_annual.update_layout(
        xaxis=dict(dtick=1)
    )

    st.plotly_chart(fig_annual, use_container_width=True)

st.divider()

st.subheader("About This Dashboard")

st.write(
    "This dashboard uses cleaned and validated hourly bicycle crossing data "
    "from October 2012 to February 2025. "
    "The analysis can support transport planning, infrastructure management "
    "and data-driven decision-making."
)

st.caption(
    "Note: Bicycle crossings represent recorded crossing events, "
    "not unique cyclists. The analysis identifies traffic patterns "
    "but does not establish their causes."
)
