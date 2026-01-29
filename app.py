import streamlit as st
import pandas as pd
from scraper import scrape_indeed_jobs, save_to_csv
import os
from io import BytesIO

st.set_page_config(
    page_title="Job Scraper",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        padding: 20px;
    }
    [data-testid="metric-container"] {
        background-color: #1f77b4;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #0d47a1;
    }
    [data-testid="metric-container"] [data-testid="stMetricLabel"] {
        color: white;
    }
    [data-testid="metric-container"] [data-testid="stMetricDelta"] {
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.sidebar.title("⚙️ Configuration")
st.sidebar.markdown("---")

job_title = st.sidebar.text_input(
    "Job Title",
    value="Python Developer",
    help="Enter the job title you want to search for"
)

location = st.sidebar.text_input(
    "Location",
    value="India",
    help="Enter the location to search in"
)

st.sidebar.markdown("---")

st.title("🔍 Job Market Scraper")
st.markdown("*Web scraping tool to find job listings from Indeed*")
st.markdown("---")

# Initialize session state for caching scraped data
if 'df' not in st.session_state:
    st.session_state.df = None
    st.session_state.scrape_timestamp = None

# Scrape button
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    if st.button("🚀 Scrape Jobs", width="stretch", help="Click to start scraping"):
        with st.spinner("🔄 Scraping in progress... This may take a minute..."):
            try:
                st.session_state.df = scrape_indeed_jobs(job_title, location)
                st.session_state.scrape_timestamp = pd.Timestamp.now()
                st.success(f"✅ Successfully scraped {len(st.session_state.df)} jobs!")
            except Exception as e:
                st.error(f"❌ Error during scraping: {str(e)}")

with col2:
    if st.button("💾 Save to CSV", width="stretch", help="Save the current data to CSV"):
        if st.session_state.df is not None:
            filename = save_to_csv(st.session_state.df, "jobs.csv")
            st.success(f"✅ Data saved to {filename}")
        else:
            st.warning("⚠️ No data to save. Please scrape first.")

# Display statistics
if st.session_state.df is not None:
    st.markdown("---")
    st.subheader("📊 Statistics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Jobs Found", len(st.session_state.df))
    
    with col2:
        unique_companies = st.session_state.df["Company"].nunique()
        st.metric("Unique Companies", unique_companies)
    
    with col3:
        unique_locations = st.session_state.df["Location"].nunique()
        st.metric("Unique Locations", unique_locations)
    
    st.markdown("---")
    
    # Display data with filtering options
    st.subheader("📋 Job Listings")
    
    # Filter options
    filter_col1, filter_col2 = st.columns(2)
    
    with filter_col1:
        company_filter = st.multiselect(
            "Filter by Company",
            options=sorted(st.session_state.df["Company"].unique()),
            help="Select one or more companies to filter"
        )
    
    with filter_col2:
        location_filter = st.multiselect(
            "Filter by Location",
            options=sorted(st.session_state.df["Location"].unique()),
            help="Select one or more locations to filter"
        )
    
    # Apply filters
    filtered_df = st.session_state.df.copy()
    
    if company_filter:
        filtered_df = filtered_df[filtered_df["Company"].isin(company_filter)]
    
    if location_filter:
        filtered_df = filtered_df[filtered_df["Location"].isin(location_filter)]
    
    # Display table
    st.dataframe(
        filtered_df,
        width="stretch",
        height=400,
        column_config={
            "Title": st.column_config.TextColumn("Job Title", width="large"),
            "Company": st.column_config.TextColumn("Company", width="medium"),
            "Location": st.column_config.TextColumn("Location", width="medium"),
        }
    )
    
    st.markdown("---")
    
    # Download data section
    st.subheader("📥 Download Data")
    
    col1, col2 = st.columns(2)
    
    with col1:
        csv_data = filtered_df.to_csv(index=False)
        st.download_button(
            label="📊 Download as CSV",
            data=csv_data,
            file_name="job_listings.csv",
            mime="text/csv",
            width="stretch"
        )
    
    with col2:
        excel_buffer = BytesIO()
        filtered_df.to_excel(excel_buffer, index=False, engine='openpyxl')
        excel_buffer.seek(0)
        st.download_button(
            label="📊 Download as Excel",
            data=excel_buffer,
            file_name="job_listings.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
    
    # Show data info
    st.markdown("---")
    st.info(f"📌 Showing {len(filtered_df)} out of {len(st.session_state.df)} jobs")
    if st.session_state.scrape_timestamp:
        st.caption(f"Last scraped: {st.session_state.scrape_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")

else:
    st.info("👋 Welcome! Click the 'Scrape Jobs' button to get started.")
    
    st.markdown("---")
    st.subheader("📖 How to use:")
    st.markdown("""
    1. **Configure Search**: Use the sidebar to set the job title and location
    2. **Scrape Data**: Click the 'Scrape Jobs' button to fetch job listings
    3. **Filter Results**: Use the filter options to narrow down results
    4. **Download Data**: Export your data as CSV or Excel
    
    ---
    **ℹ️ Note:** Web scraping may take a minute. Please be patient.
    """)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: gray; font-size: 12px;">
    Built with ❤️ using Streamlit | Web Scraping with Selenium
    </div>
    """,
    unsafe_allow_html=True
)
