# E-Commerce Delivery & Customer Experience Analysis

## Project Overview
An end-to-end data analytics project using the **Brazilian E-Commerce Public Dataset by Olist** to analyse sales performance, delivery efficiency, customer reviews, and payment behaviour.

The project focuses on identifying business trends and operational issues through data analysis and interactive visualisation.

## Tools & Technologies
- **Python (Pandas):** Data cleaning and preprocessing
- **MySQL:** Database management and SQL analysis
- **Power BI:** Interactive dashboard development
- **DAX:** KPI calculations and business metrics

## Project Workflow
1. Cleaned and preprocessed raw datasets using Python.
2. Imported and organised nine related datasets into MySQL.
3. Performed SQL-based business analysis.
4. Created 12 DAX measures for business KPIs.
5. Developed a two-page interactive Power BI dashboard with KPI cards, charts, and Year/State slicers.

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Product Revenue | R$13.59 Million |
| On-Time Delivery Rate | 91.89% |
| Late Delivery Rate | 8.11% |
| Average Delivery Time | 12.56 Days |
| Average Order Value | R$137.75 |
| Average Review Score | 4.09 / 5 |
| Cancelled Orders | 625 |

*Note: Product revenue is calculated using product prices and excludes freight charges.*

## Key Business Insights
- Late-delivered orders had a lower average review score (2.57) than on-time reviewed orders (4.29), indicating an association between delivery delays and customer satisfaction.
- Alagoas recorded the highest late-delivery rate at 23.93%.
- São Paulo recorded the highest number of late orders (2,387).
- March 2018 showed a notable increase in late deliveries, with a rate of 21.36%.

*These findings indicate associations and trends; they do not establish causation.*

## Power BI Dashboard



### 1. Business Overview

![Business Overview](reports/business-overview.png)

### 2. Delivery & Customer Experience Analysis

![Delivery and Customer Insights](reports/delivery-customer-insights.png)

### 2. Delivery & Customer Experience Analysis
- Customer review score distribution
- Revenue by product category
- Payment method distribution
- Monthly customer review trends

The dashboard includes interactive Year and State slicers to explore business performance across different periods and locations.

## Future Scope
- Delivery delay prediction
- Customer segmentation
- Sales forecasting

## Dataset
Brazilian E-Commerce Public Dataset by Olist.

## Project Classification
**Data Analytics | Business Intelligence | E-Commerce Analytics**
