import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# ==========================================
# SETUP & CONFIGURATION
# ==========================================
output_dir = "VoyageHorizon_Data"
os.makedirs(output_dir, exist_ok=True)

# Set seed for reproducible data
np.random.seed(42)
random.seed(42)

print("Starting Voyage Horizon Enterprise Data Generation...")
print(f"Files will be saved to: {os.path.abspath(output_dir)}")

# Global Variables used across multiple tables
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = pd.date_range(start_date, end_date)
agent_ids = np.arange(1000, 1150)
customer_ids = np.arange(50000, 55000)
package_ids = np.arange(200, 210)

# ==========================================
# 1. DIMENSION TABLES (Lookups)
# ==========================================
print("Generating Dimension Tables...")

# 1. D_Calendar
d_calendar = pd.DataFrame({
    'Date': date_range,
    'Year': date_range.year,
    'MonthNum': date_range.month,
    'MonthName': date_range.strftime('%b'),
    'Quarter': date_range.quarter,
    'DayOfWeek': date_range.strftime('%A')
})
d_calendar.to_csv(f"{output_dir}/D_Calendar.csv", index=False)

# 2. D_CallCenters
d_call_centers = pd.DataFrame({
    'CenterID': [1, 2, 3, 4],
    'Location': ['Cairo, Egypt', 'Manila, Philippines', 'London, UK', 'Bogota, Colombia'],
    'Manager': ['Omar T.', 'Maria Santos', 'James Miller', 'Sofia Velez']
})
d_call_centers.to_csv(f"{output_dir}/D_CallCenters.csv", index=False)

# 3. D_AgentRoles
d_agent_roles = pd.DataFrame({
    'RoleID': [101, 102, 103],
    'RoleName': ['Tier 1 Support', 'Tier 2 Escalation', 'Outbound Sales']
})
d_agent_roles.to_csv(f"{output_dir}/D_AgentRoles.csv", index=False)

# 4. D_Agents
d_agents = pd.DataFrame({
    'AgentID': agent_ids,
    'CenterID': np.random.choice([1, 2, 3, 4], 150, p=[0.4, 0.3, 0.1, 0.2]),
    'RoleID': np.random.choice([101, 102, 103], 150, p=[0.6, 0.2, 0.2]),
    'HireDate': [start_date - timedelta(days=random.randint(100, 1000)) for _ in range(150)]
})
d_agents.to_csv(f"{output_dir}/D_Agents.csv", index=False)

# 5. D_Customers
d_customers = pd.DataFrame({
    'CustomerID': customer_ids,
    'CountryOrigin': np.random.choice(['USA', 'UK', 'Germany', 'UAE', 'Australia'], 5000),
    'LifetimeTier': np.random.choice(['Standard', 'Silver', 'Gold', 'Platinum'], 5000, p=[0.5, 0.3, 0.15, 0.05])
})
d_customers.to_csv(f"{output_dir}/D_Customers.csv", index=False)

# 6. D_Destinations
d_destinations = pd.DataFrame({
    'DestinationID': [1, 2, 3, 4, 5],
    'Country': ['Maldives', 'Italy', 'Japan', 'Egypt', 'Mexico'],
    'Region': ['Asia', 'Europe', 'Asia', 'Africa', 'Americas']
})
d_destinations.to_csv(f"{output_dir}/D_Destinations.csv", index=False)

# 7. D_Packages
d_packages = pd.DataFrame({
    'PackageID': package_ids,
    'DestinationID': np.random.choice([1, 2, 3, 4, 5], 10),
    'PackageName': ['Honeymoon Escape', 'Roman Holiday', 'Tokyo Neon', 'Nile Cruise', 'Cancun Resort', 
                    'Maldives Villa', 'Venice Canal', 'Kyoto Zen', 'Pyramids Tour', 'Tulum Ruins'],
    'BaseCost': np.random.uniform(800, 5000, 10).round(2)
})
d_packages.to_csv(f"{output_dir}/D_Packages.csv", index=False)

# 8. D_BookingChannels
pd.DataFrame({'ChannelID': [1, 2, 3, 4], 'ChannelName': ['Web', 'App', 'Inbound Call', 'Outbound Call']}).to_csv(f"{output_dir}/D_BookingChannels.csv", index=False)

# 9. D_CallReasons
pd.DataFrame({'ReasonID': [1, 2, 3, 4], 'ReasonDesc': ['New Booking', 'Modify Dates', 'Cancellation', 'Complaint']}).to_csv(f"{output_dir}/D_CallReasons.csv", index=False)

# 10. D_CallResolutions
pd.DataFrame({'ResolutionID': [1, 2, 3], 'ResolutionStatus': ['Resolved - FCR', 'Escalated', 'Dropped']}).to_csv(f"{output_dir}/D_CallResolutions.csv", index=False)

# 11. D_FeedbackCategories
pd.DataFrame({'CategoryID': [1, 2, 3], 'CategoryName': ['Agent Politeness', 'Wait Time', 'System Issue']}).to_csv(f"{output_dir}/D_FeedbackCategories.csv", index=False)

# 12. D_Airlines
d_airlines = pd.DataFrame({
    'AirlineID': [10, 20, 30, 40, 50],
    'AirlineName': ['Skyward Air', 'Oceanic Airlines', 'Global Express', 'Horizon Flights', 'Budget Wings']
})
d_airlines.to_csv(f"{output_dir}/D_Airlines.csv", index=False)

# 13. D_Hotels
d_hotels = pd.DataFrame({
    'HotelID': np.arange(500, 510),
    'DestinationID': [1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 
    'HotelName': ['Coral Reef Resort', 'Azure Villa', 'Roma Grand', 'Piazza Inn', 'Tokyo Tower Hotel', 
                  'Neon Nights Inn', 'Nile Oasis', 'Cairo Luxury', 'Cancun Sun Resort', 'Maya Beach Hotel'],
    'StarRating': [5, 4, 5, 3, 4, 3, 5, 4, 5, 4]
})
d_hotels.to_csv(f"{output_dir}/D_Hotels.csv", index=False)

# 14. D_PaymentMethods
d_payment_methods = pd.DataFrame({
    'PaymentID': [1, 2, 3],
    'Method': ['Credit Card', 'Bank Transfer', 'Installments']
})
d_payment_methods.to_csv(f"{output_dir}/D_PaymentMethods.csv", index=False)


# ==========================================
# 2. FACT TABLES (The messy transactions)
# ==========================================
print("Generating Fact Tables (This may take a moment)...")

# 15. F_Bookings
num_bookings = 10000
booking_dates = [start_date + timedelta(days=random.randint(0, 700)) for _ in range(num_bookings)]
departure_dates = [b + timedelta(days=random.randint(14, 180)) for b in booking_dates]
return_dates = [d + timedelta(days=random.randint(3, 14)) for d in departure_dates]

f_bookings = pd.DataFrame({
    'BookingID': np.arange(100000, 100000 + num_bookings),
    'CustomerID': np.random.choice(customer_ids, num_bookings),
    'PackageID': np.random.choice(package_ids, num_bookings),
    'AgentID': np.random.choice(agent_ids, num_bookings),
    'ChannelID': np.random.choice([1, 2, 3, 4], num_bookings, p=[0.4, 0.3, 0.2, 0.1]),
    'BookingDate': booking_dates,
    'FlightDepartureDate': departure_dates,
    'ReturnDate': return_dates,
    'Revenue': np.random.normal(2500, 800, num_bookings).round(2),
    'Cost': np.random.normal(1800, 500, num_bookings).round(2)
})
f_bookings['Revenue'] = np.where(f_bookings['Revenue'] < f_bookings['Cost'], f_bookings['Cost'] * 1.2, f_bookings['Revenue'])
f_bookings.to_csv(f"{output_dir}/F_Bookings.csv", index=False)

# 16. F_CallLogs
num_calls = 30000
f_call_logs = pd.DataFrame({
    'CallID': np.arange(1, num_calls + 1),
    'AgentID': np.random.choice(agent_ids, num_calls),
    'CustomerID': np.random.choice(customer_ids, num_calls),
    'CallDate': [start_date + timedelta(days=random.randint(0, 730)) for _ in range(num_calls)],
    'ReasonID': np.random.choice([1, 2, 3, 4], num_calls, p=[0.4, 0.3, 0.1, 0.2]),
    'ResolutionID': np.random.choice([1, 2, 3], num_calls, p=[0.7, 0.2, 0.1]),
    'DurationSeconds': np.random.exponential(scale=300, size=num_calls).round(0),
    'HoldTimeSeconds': np.random.exponential(scale=60, size=num_calls).round(0)
})
f_call_logs.to_csv(f"{output_dir}/F_CallLogs.csv", index=False)

# 17. F_CustomerFeedback
feedback_calls = f_call_logs.sample(5000).copy()
feedback_calls['CSAT'] = np.where(feedback_calls['HoldTimeSeconds'] > 120, 
                                  np.random.randint(1, 4, 5000), 
                                  np.random.randint(3, 6, 5000)) 
feedback_calls['NPS'] = np.where(feedback_calls['CSAT'] >= 4, 9, 
                                 np.where(feedback_calls['CSAT'] == 3, 7, 4))
feedback_calls['CategoryID'] = np.random.choice([1, 2, 3], 5000)

f_customer_feedback = pd.DataFrame({
    'FeedbackID': np.arange(1, 5001),
    'CallID': feedback_calls['CallID'],
    'CustomerID': feedback_calls['CustomerID'],
    'CSAT_Score': feedback_calls['CSAT'],
    'NPS_Score': feedback_calls['NPS'],
    'CategoryID': feedback_calls['CategoryID']
})
f_customer_feedback.to_csv(f"{output_dir}/F_CustomerFeedback.csv", index=False)

# 18. F_Cancellations
cancelled_bookings = f_bookings.sample(int(num_bookings * 0.05)).copy()
f_cancellations = pd.DataFrame({
    'CancellationID': np.arange(1, len(cancelled_bookings) + 1),
    'BookingID': cancelled_bookings['BookingID'],
    'CancelDate': [d + timedelta(days=random.randint(1, 30)) for d in cancelled_bookings['BookingDate']],
    'ReasonID': np.random.choice([3], len(cancelled_bookings)),
    'RefundAmount': (cancelled_bookings['Revenue'] * 0.8).round(2), 
    'PenaltyFee': (cancelled_bookings['Revenue'] * 0.2).round(2)    
})
f_cancellations.to_csv(f"{output_dir}/F_Cancellations.csv", index=False)

# 19. F_WebsiteTraffic
traffic_data = []
for d in date_range:
    for region in ['North America', 'Europe', 'Asia', 'Middle East']:
        visitors = int(np.random.normal(5000, 1500))
        conversions = int(visitors * np.random.uniform(0.01, 0.05)) 
        traffic_data.append([d, region, max(0, visitors), max(0, conversions)])

f_website_traffic = pd.DataFrame(traffic_data, columns=['TrafficDate', 'Region', 'UniqueVisitors', 'Conversions'])
f_website_traffic.to_csv(f"{output_dir}/F_WebsiteTraffic.csv", index=False)

# 20. F_AgentShiftLogs
shift_data = []
shift_id = 1
for d in date_range:
    working_agents = np.random.choice(agent_ids, 100, replace=False)
    for agent in working_agents:
        start_hour = random.randint(8, 10)
        login_time = d + timedelta(hours=start_hour, minutes=random.randint(0, 59))
        logout_time = login_time + timedelta(hours=8, minutes=random.randint(-30, 60))
        shift_data.append([shift_id, agent, d, login_time, logout_time])
        shift_id += 1

f_agent_shift_logs = pd.DataFrame(shift_data, columns=['ShiftID', 'AgentID', 'ShiftDate', 'LoginTime', 'LogoutTime'])
f_agent_shift_logs.to_csv(f"{output_dir}/F_AgentShiftLogs.csv", index=False)

print("✅ Success! All 20 files have been generated.")
print("Ready to import into Power BI via Get Data -> Folder.")