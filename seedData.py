import os
import django
import random

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AIpredictor.settings') # REPLACE 'your_project_name'
django.setup()

from enquiries.models import Enquiry

# Data Pools
names = [
    "Aarav Patel", "Vihaan Sharma", "Aditya Verma", "Sai Iyer", "Arjun Reddy",
    "Reyansh Singh", "Muhammad Khan", "Rohan Gupta", "Ishaan Malhotra", "Dhruv Joshi",
    "Ananya Das", "Diya Rao", "Saanvi Nair", "Aadhya Mehta", "Pari Kapoor",
    "Kiara Jain", "Fatima Sheikh", "Riya Chopra", "Myra Saxena", "Sarah D'Souza",
    "Vikram Chatterjee", "Rahul Dravid", "Amitabh Bachchan", "Narendra Modi", "Suresh Raina",
    "Karthik Aryan", "Deepika Padukone", "Priyanka Chopra", "Ranveer Singh", "Alia Bhatt",
    "Virat Kohli", "Rohit Sharma", "MS Dhoni", "Sachin Tendulkar", "Sourav Ganguly",
    "Hardik Pandya", "Ravindra Jadeja", "Jasprit Bumrah", "Rishabh Pant", "KL Rahul",
    "Shreyas Iyer", "Shubman Gill", "Ishan Kishan", "Suryakumar Yadav", "Axar Patel",
    "Kuldeep Yadav", "Yuzvendra Chahal", "Mohammed Shami", "Mohammed Siraj", "Shardul Thakur"
]

cities = ["Mumbai", "Delhi", "Bangalore", "Pune", "Nashik", "Coimbatore"]
prop_types = ["flat", "villa", "plot"]

def generate_data():
    data = []
    print("Generating 50 records...")

    for i in range(50):
        # 1. Random Basic Details
        name = names[i]
        age = random.randint(24, 65)
        city = random.choice(cities)
        prop_type = random.choice(prop_types)
        
        # 2. Income Logic (Annual INR)
        # Random income between 5 Lakhs and 80 Lakhs
        income = random.randint(5, 80) * 100000 
        
        # 3. Budget Logic
        # Budget is usually 3-6x of income for a loan, or higher if savings.
        # Let's say Budget is roughly between 30L and 3Cr
        budget = random.randint(30, 300) * 100000

        # 4. Interest Logic (To help the AI learn patterns)
        follow_up = random.randint(0, 8)
        site_visited = random.choice([True, False])
        
        # 5. Determine 'Booked' status based on simple rules (so AI can find a pattern)
        # If they visited the site AND have good budget/income ratio, higher chance of booking.
        booked = False
        
        if site_visited and follow_up > 2:
            # High interest
            if budget <= (income * 10): # Affordable
                booked = True if random.random() > 0.3 else False # 70% chance
        elif not site_visited:
            # Low interest
            booked = True if random.random() > 0.9 else False # 10% chance (maybe remote booking)

        # Create Object
        enquiry = Enquiry(
            name=name,
            age=age,
            income=income,
            city=city,
            property_type=prop_type,
            budget=budget,
            follow_up=follow_up,
            site_visited=site_visited,
            booked=booked
        )
        data.append(enquiry)

    # Bulk create for efficiency
    Enquiry.objects.bulk_create(data)
    print(f"Successfully created {len(data)} Enquiry records!")

if __name__ == '__main__':
    generate_data()