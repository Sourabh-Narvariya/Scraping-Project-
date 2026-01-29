"""
Web Scraper Module for Indeed Jobs
Extracts job data from Indeed.com
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd
from typing import List, Dict


def scrape_indeed_jobs(job_title: str = "Python Developer", location: str = "India") -> pd.DataFrame:
    """
    Scrape job listings from Indeed.com
    
    Args:
        job_title: Job title to search for
        location: Location to search in
        
    Returns:
        DataFrame containing job data
    """
    
    # Browser setup
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    
    try:
        # Construct URL for Indeed search
        search_url = f"https://in.indeed.com/jobs?q={job_title.replace(' ', '+')}&l={location.replace(' ', '+')}"
        driver.get(search_url)
        time.sleep(8)
        
        # Find job cards
        jobs = driver.find_elements(By.CSS_SELECTOR, "div.job_seen_beacon")
        print(f"Jobs found: {len(jobs)}")
        
        job_data = []
        
        # Extract data
        for job in jobs:
            # Job Title
            try:
                title = job.find_element(By.CSS_SELECTOR, "h2.jobTitle").text
            except:
                title = "Not Available"
            
            # Company Name (MULTI SELECTOR)
            company = "Not Available"
            company_selectors = [
                "span.companyName",
                "span[data-testid='company-name']",
                "span.company"
            ]
            
            for selector in company_selectors:
                try:
                    company = job.find_element(By.CSS_SELECTOR, selector).text
                    if company:
                        break
                except:
                    pass
            
            # Location (MULTI SELECTOR)
            location_text = "Not Available"
            location_selectors = [
                "div.companyLocation",
                "div[data-testid='text-location']",
                "span.companyLocation"
            ]
            
            for selector in location_selectors:
                try:
                    location_text = job.find_element(By.CSS_SELECTOR, selector).text
                    if location_text:
                        break
                except:
                    pass
            
            job_data.append({
                "Title": title,
                "Company": company,
                "Location": location_text
            })
        
        df = pd.DataFrame(job_data)
        print(f"Extracted records: {len(df)}")
        
        return df
        
    finally:
        driver.quit()


def save_to_csv(df: pd.DataFrame, filename: str = "jobs.csv") -> str:
    """
    Save scraped data to CSV file
    
    Args:
        df: DataFrame to save
        filename: Output filename
        
    Returns:
        Path to saved file
    """
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")
    return filename
