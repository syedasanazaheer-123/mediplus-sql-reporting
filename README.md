
# MediPlus Pharmacy – Channel Analytics

## Project Overview
This project analyses fictional pharmacy website visits and orders
using Python, SQLite and SQL.

## Dataset
- 1,000 website visits
- Orders generated from website visits
- Four marketing channels: Search, Social, Email and Walk-in
- Data period: December 2026

## SQL Analysis
Three business questions were analysed:
1. How many visits came from each channel?
2. How many orders came from each channel?
3. How much sales revenue did each channel generate?

## Key Findings
- Search generated the highest number of visits (383).
- Email generated the highest number of orders (67).
- Email also generated the highest sales (177,195).
- Walk-in generated the lowest number of visits (118).

## Project Structure
- data/: CSV datasets and SQLite database
- scripts/: Python data-generation script
- queries/: SQL analysis queries
- results/: Channel analysis results

## Tools Used
Python, Pandas, SQLite and SQL.

## Important Note
All data is fictional and created for learning and demonstration.
The findings should not be treated as actual pharmacy business results.

## Refresh Instructions
Run the following command to regenerate the sample data and database:

    !python scripts/generate_data.py
