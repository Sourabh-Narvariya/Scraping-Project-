# 🔍 Job Market Scraper

A web scraping application that fetches job listings from Indeed.com and displays them in an interactive Streamlit frontend.

## Features

✅ **Web Scraping**: Automatically scrape job listings from Indeed  
✅ **Interactive Dashboard**: Beautiful Streamlit interface  
✅ **Real-time Filtering**: Filter jobs by company and location  
✅ **Data Export**: Download results as CSV or Excel  
✅ **Statistics**: View job market insights  
✅ **Session State**: Data persists during your session  

## Project Structure

```
├── app.py              # Main Streamlit application
├── scraper.py          # Web scraping logic
├── main.py             # Entry point
├── pyproject.toml      # Project configuration
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Installation

### Using uv (Recommended)

```bash
uv sync
```

### Using pip

```bash
pip install -r requirements.txt
```

## Usage

### Run the Streamlit App

```bash
streamlit run app.py
```

Or using the main entry point:

```bash
python main.py
```

The app will open in your default browser at `http://localhost:8501`

## How to Use the App

1. **Configure Search**
   - Enter the job title (e.g., "Python Developer")
   - Enter the location (e.g., "India", "USA")

2. **Scrape Jobs**
   - Click "🚀 Scrape Jobs" button
   - Wait for the scraping to complete (1-2 minutes)

3. **Filter Results**
   - Use dropdown filters to narrow down by company or location
   - View statistics about the job market

4. **Download Data**
   - Download filtered results as CSV or Excel
   - Or save all data to a CSV file using "💾 Save to CSV"

## Dependencies

- **selenium**: Web browser automation
- **webdriver-manager**: Automatic ChromeDriver management
- **pandas**: Data manipulation and analysis
- **streamlit**: Web application framework
- **openpyxl**: Excel file support

## How It Works

### Web Scraping Process
1. Uses Selenium WebDriver to automate Chrome browser
2. Navigates to Indeed.com job search
3. Waits for JavaScript content to load
4. Extracts job title, company, and location using CSS selectors
5. Handles missing data gracefully with "Not Available" fallback
6. Returns data as a Pandas DataFrame

### Frontend
- Built with Streamlit for rapid development
- Session state caching to avoid repeated scrapes
- Interactive filters and statistics
- Export functionality for CSV and Excel formats

## Troubleshooting

### ChromeDriver Issues
- The app automatically downloads the correct ChromeDriver version
- Ensure Chrome browser is installed on your system

### Scraping Fails
- The website structure may have changed
- Try waiting longer (adjust sleep time in `scraper.py`)
- Check your internet connection

### Streamlit Not Found
```bash
pip install streamlit
```

## Customization

### Change Search Parameters
Edit in `app.py` sidebar:
```python
job_title = st.sidebar.text_input("Job Title", value="Your Job Title")
location = st.sidebar.text_input("Location", value="Your Location")
```

### Add More Fields to Scrape
Modify `scraper.py` to extract additional data like salary, job description, etc.

### Customize Styling
Edit the CSS in `app.py` under the `st.markdown()` section

## Performance Tips

- Scraping takes 1-2 minutes per request
- Results are cached in session state
- Use filters to reduce data before exporting
- Consider implementing pagination for large datasets

## Future Enhancements

- Add job description scraping
- Implement salary extraction
- Add scheduled scraping tasks
- Support for multiple job boards
- Advanced analytics and visualization

## License

MIT License

## Author

Created with ❤️ for web scraping enthusiasts

---

**Note**: This tool is for educational purposes. Always respect website's terms of service and robots.txt when scraping.
