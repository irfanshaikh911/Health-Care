"""
Generate comprehensive synthetic hospital database for HealthClear platform
Creates realistic data for 50+ hospitals across Pune and Mumbai
"""

import json
import random

# Hospital names and locations
PUNE_HOSPITALS = [
    ("Ruby Hall Clinic", "Sassoon Road", 1987, 750),
    ("Sahyadri Super Speciality Hospital", "Deccan Gymkhana", 2008, 450),
    ("Deenanath Mangeshkar Hospital", "Erandwane", 1991, 500),
    ("Jehangir Hospital", "Sassoon Road", 1946, 350),
    ("Aditya Birla Memorial Hospital", "Chinchwad", 2014, 400),
    ("Poona Hospital", "Sadashiv Peth", 1969, 300),
    ("KEM Hospital", "Rasta Peth", 1966, 600),
    ("Inamdar Multispeciality Hospital", "Fatima Nagar", 2006, 250),
    ("Sancheti Hospital", "Shivaji Nagar", 1972, 200),
    ("Noble Hospital", "Hadapsar", 1998, 350),
    ("Surya Hospital", "Wakad", 2012, 280),
    ("Oyster and Pearl Hospital", "Kharadi", 2015, 220),
    ("Manipal Hospital", "Kharadi", 2016, 400),
    ("Columbia Asia Hospital", "Kharadi", 2013, 200),
    ("Cloudnine Hospital", "Kalyani Nagar", 2011, 150),
    ("Motherhood Hospital", "Kharadi", 2010, 120),
    ("Apex Hospital", "Pimpri", 2005, 180),
    ("Lifeline Hospital", "Pimpri Chinchwad", 2007, 160),
    ("Symbiosis Hospital", "Lavale", 2009, 200),
    ("Lokmanya Hospital", "Pimpri", 1995, 250),
    ("Ratna Memorial Hospital", "Pimpri", 2000, 180),
    ("Shree Hospital", "Pimple Saudagar", 2008, 150),
    ("Lotus Hospital", "Kothrud", 2010, 140),
    ("Sai Hospital", "Aundh", 2005, 160),
    ("Chellaram Hospital", "Bavdhan", 2012, 180),
    ("Shree Clinic", "Shivaji Nagar", 2003, 100),
    ("Prayag Hospital", "Chinchwad", 2006, 140),
    ("Joshi Hospital", "Hadapsar", 2004, 120),
    ("Sanjeevan Hospital", "Pimpri", 2009, 130),
    ("Shri Hospital", "Kothrud", 2011, 110)
]

MUMBAI_HOSPITALS = [
    ("Lilavati Hospital", "Bandra West", 1978, 600),
    ("Breach Candy Hospital", "Breach Candy", 1950, 450),
    ("Hinduja Hospital", "Mahim", 1951, 550),
    ("Kokilaben Dhirubhai Ambani Hospital", "Andheri West", 2009, 750),
    ("Nanavati Super Speciality Hospital", "Vile Parle", 1950, 600),
    ("Jaslok Hospital", "Pedder Road", 1973, 350),
    ("Wockhardt Hospital", "Mira Road", 2014, 350),
    ("Fortis Hospital", "Mulund", 2007, 300),
    ("Jupiter Hospital", "Thane", 2007, 400),
    ("Hiranandani Hospital", "Powai", 2004, 350),
    ("Global Hospital", "Parel", 2010, 400),
    ("Tata Memorial Hospital", "Parel", 1941, 600),
    ("Bombay Hospital", "Marine Lines", 1952, 750),
    ("Bhatia Hospital", "Tardeo", 1952, 200),
    ("Holy Family Hospital", "Bandra West", 1947, 250),
    ("Holy Spirit Hospital", "Andheri East", 1962, 180),
    ("Criticare Hospital", "Andheri West", 2000, 200),
    ("Surya Hospital", "Santa Cruz West", 2005, 180),
    ("SevenHills Hospital", "Andheri East", 2004, 250),
    ("Zynova Shalby Hospital", "Ghatkopar West", 2016, 200)
]

DEPARTMENTS = [
    ("Cardiology", ["Angioplasty", "Bypass Surgery", "Pacemaker Implantation", "Cardiac Catheterization", "Valve Replacement"]),
    ("Orthopedics", ["Knee Replacement", "Hip Replacement", "Spine Surgery", "Arthroscopy", "Fracture Treatment"]),
    ("Neurology", ["Brain Surgery", "Spine Surgery", "Stroke Treatment", "Epilepsy Treatment"]),
    ("Oncology", ["Chemotherapy", "Radiation Therapy", "Cancer Surgery", "Immunotherapy"]),
    ("Gastroenterology", ["Endoscopy", "Colonoscopy", "Liver Surgery", "Gallbladder Surgery"]),
    ("Urology", ["Kidney Stone Removal", "Prostate Surgery", "Dialysis", "Kidney Transplant"]),
    ("Pediatrics", ["NICU Care", "Pediatric Surgery", "Vaccination", "Child Development"]),
    ("Gynecology", ["Normal Delivery", "C-Section", "Hysterectomy", "Infertility Treatment"]),
    ("ENT", ["Tonsillectomy", "Sinus Surgery", "Ear Surgery", "Throat Surgery"]),
    ("Ophthalmology", ["Cataract Surgery", "LASIK", "Retina Surgery", "Glaucoma Treatment"])
]

PROCEDURES_COST = {
    "Knee Replacement": (280000, 450000),
    "Hip Replacement": (250000, 400000),
    "Angioplasty": (140000, 250000),
    "Bypass Surgery": (300000, 500000),
    "Normal Delivery": (20000, 50000),
    "C-Section": (50000, 100000),
    "Appendectomy": (40000, 80000),
    "Kidney Stone Removal": (60000, 120000),
    "Cataract Surgery": (30000, 60000),
    "Hernia Repair": (50000, 90000),
    "Gallbladder Surgery": (70000, 130000),
    "Hysterectomy": (80000, 150000),
    "Tonsillectomy": (25000, 50000),
    "Spine Surgery": (250000, 450000),
    "Brain Surgery": (400000, 800000),
    "Cancer Surgery": (200000, 500000),
    "Dialysis": (2000, 4000),
    "Chemotherapy": (50000, 150000)
}

INSURANCE_COMPANIES = [
    "Star Health", "HDFC ERGO", "ICICI Lombard", "Care Health", 
    "Bajaj Allianz", "Max Bupa", "Reliance Health", "National Insurance",
    "New India Assurance", "Oriental Insurance"
]

TPA_PROVIDERS = [
    "Medi Assist", "Paramount Health", "Vidal Health", 
    "Good Health", "Health India", "Raksha TPA"
]

FACILITIES = [
    "24/7 Emergency", "Blood Bank", "Pharmacy", "Ambulance Service",
    "Diagnostic Center", "CT Scan", "MRI", "X-Ray", "Ultrasound",
    "Cafeteria", "ATM", "Parking", "Wi-Fi", "Wheelchair Access"
]

def generate_hospital(hospital_id, name, area, city, established_year, total_beds):
    """Generate a complete hospital record"""
    
    # Calculate bed distribution
    icu_beds = int(total_beds * 0.12)
    general_beds = int(total_beds * 0.55)
    private_beds = int(total_beds * 0.20)
    semi_private_beds = int(total_beds * 0.10)
    deluxe_beds = total_beds - (icu_beds + general_beds + private_beds + semi_private_beds)
    
    # Generate rating
    rating = round(random.uniform(4.3, 4.9), 1)
    reviews = random.randint(150, 1500)
    
    # Select random departments (4-8)
    num_depts = random.randint(4, 8)
    selected_depts = random.sample(DEPARTMENTS, num_depts)
    
    departments = []
    for dept_name, procedures in selected_depts:
        departments.append({
            "name": dept_name,
            "specialists": random.randint(4, 15),
            "rating": round(random.uniform(4.4, 4.9), 1),
            "procedures": procedures
        })
    
    # Generate costs
    consultation_general = random.choice([500, 600, 700, 800, 900, 1000])
    consultation_specialist = consultation_general + random.choice([400, 500, 600, 700, 800])
    
    room_charges = {
        "general": random.randint(1200, 2500),
        "semi_private": random.randint(2800, 4500),
        "private": random.randint(5500, 9000),
        "deluxe": random.randint(9000, 15000),
        "icu": random.randint(10000, 18000)
    }
    
    # Generate procedure costs
    common_procedures = {}
    for proc_name, (min_cost, max_cost) in list(PROCEDURES_COST.items())[:random.randint(5, 10)]:
        avg_cost = (min_cost + max_cost) // 2
        variance = random.uniform(0.9, 1.1)
        common_procedures[proc_name] = {
            "min": int(min_cost * variance),
            "max": int(max_cost * variance),
            "average": int(avg_cost * variance),
            "includes": ["Surgery/Procedure", "Hospital Stay", "Medications", "Follow-up"]
        }
    
    # Insurance
    num_insurance = random.randint(4, 8)
    accepted_insurance = random.sample(INSURANCE_COMPANIES, num_insurance)
    num_tpa = random.randint(2, 4)
    tpa = random.sample(TPA_PROVIDERS, num_tpa)
    
    # Facilities
    num_facilities = random.randint(8, 14)
    facilities = random.sample(FACILITIES, num_facilities)
    
    # Accreditations
    accreditations = ["NABH"]
    if random.random() > 0.5:
        accreditations.append("NABL")
    if random.random() > 0.8:
        accreditations.append("JCI")
    
    # Contact
    phone_suffix = str(random.randint(10000000, 99999999))
    
    # Location (approximate coordinates)
    if city == "Pune":
        lat = round(18.5 + random.uniform(-0.1, 0.1), 4)
        lon = round(73.85 + random.uniform(-0.1, 0.1), 4)
    else:  # Mumbai
        lat = round(19.07 + random.uniform(-0.1, 0.1), 4)
        lon = round(72.87 + random.uniform(-0.1, 0.1), 4)
    
    hospital_type = random.choice(["Multi-Specialty", "Super-Specialty", "Specialty"])
    
    return {
        "hospital_id": hospital_id,
        "name": name,
        "city": city,
        "area": area,
        "type": hospital_type,
        "rating": rating,
        "total_reviews": reviews,
        "established_year": established_year,
        "beds": {
            "total": total_beds,
            "icu": icu_beds,
            "general": general_beds,
            "private": private_beds,
            "semi_private": semi_private_beds,
            "deluxe": deluxe_beds
        },
        "departments": departments,
        "costs": {
            "consultation": {
                "general": consultation_general,
                "specialist": consultation_specialist
            },
            "room_charges_per_day": room_charges,
            "common_procedures": common_procedures
        },
        "insurance": {
            "accepted": accepted_insurance,
            "cashless": True,
            "tpa": tpa
        },
        "facilities": facilities,
        "accreditations": accreditations,
        "contact": {
            "phone": f"+91-{phone_suffix[:2]}-{phone_suffix[2:]}",
            "email": f"info@{name.lower().replace(' ', '')}.com",
            "website": f"https://{name.lower().replace(' ', '')}.com",
            "emergency": f"+91-{phone_suffix[:2]}-{phone_suffix[2:8]}1"
        },
        "location": {
            "latitude": lat,
            "longitude": lon,
            "address": f"{area}, {city}"
        }
    }

def generate_all_hospitals():
    """Generate all hospitals"""
    hospitals = []
    
    # Pune hospitals
    for idx, (name, area, year, beds) in enumerate(PUNE_HOSPITALS, 1):
        hospital_id = f"PUN{idx:03d}"
        hospital = generate_hospital(hospital_id, name, area, "Pune", year, beds)
        hospitals.append(hospital)
    
    # Mumbai hospitals
    for idx, (name, area, year, beds) in enumerate(MUMBAI_HOSPITALS, 1):
        hospital_id = f"MUM{idx:03d}"
        hospital = generate_hospital(hospital_id, name, area, "Mumbai", year, beds)
        hospitals.append(hospital)
    
    return hospitals

if __name__ == "__main__":
    hospitals = generate_all_hospitals()
    
    # Save to JSON
    with open("backend/app/data/hospitals.json", "w", encoding="utf-8") as f:
        json.dump(hospitals, f, indent=2, ensure_ascii=False)
    
    print(f"Generated {len(hospitals)} hospitals")
    print(f"   - Pune: {len(PUNE_HOSPITALS)} hospitals")
    print(f"   - Mumbai: {len(MUMBAI_HOSPITALS)} hospitals")
    print(f"   - Total beds: {sum(h['beds']['total'] for h in hospitals)}")
