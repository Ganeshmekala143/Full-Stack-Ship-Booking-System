import pymongo
from pymongo import MongoClient

# Connection configuration
MONGODB_URI = "mongodb+srv://ganeshmekala608_db_user:Ganesh%40143" + "@" + "cluster0.vfipasx.mongodb.net/"
client = MongoClient(MONGODB_URI)
db = client['ship_booking_db']

print("Connecting to MongoDB and clearing existing collections...")
db.passengers.delete_many({})
db.ships.delete_many({})
db.schedules.delete_many({})
db.bookings.delete_many({})
db.payments.delete_many({})
db.counters.delete_many({})

print("Initializing counters...")
db.counters.insert_one({"_id": "passengers", "sequence_value": 101})
db.counters.insert_one({"_id": "ships", "sequence_value": 206})
db.counters.insert_one({"_id": "schedules", "sequence_value": 310})
db.counters.insert_one({"_id": "bookings", "sequence_value": 401})
db.counters.insert_one({"_id": "payments", "sequence_value": 501})

print("Seeding premium ships...")
ships_list = [
    {
        "ship_id": 201,
        "ship_name": "Ocean Paradise",
        "ship_type": "Cruise Ship",
        "capacity": 500,
        "operator_name": "Royal Ocean Cruises",
        "status": "Active"
    },
    {
        "ship_id": 202,
        "ship_name": "Sea Breeze Ferry",
        "ship_type": "Ferry",
        "capacity": 150,
        "operator_name": "Coastal Liners",
        "status": "Active"
    },
    {
        "ship_id": 203,
        "ship_name": "Ganges Queen",
        "ship_type": "River Cruise",
        "capacity": 80,
        "operator_name": "Ganges River Expeditions",
        "status": "Active"
    },
    {
        "ship_id": 204,
        "ship_name": "Royal Vista",
        "ship_type": "Cruise Ship",
        "capacity": 400,
        "operator_name": "Elite Cruises",
        "status": "Active"
    },
    {
        "ship_id": 205,
        "ship_name": "Adonia Yacht",
        "ship_type": "Yacht",
        "capacity": 20,
        "operator_name": "Luxury Yacht Charters",
        "status": "Active"
    },
    {
        "ship_id": 206,
        "ship_name": "Sindhudurg Express",
        "ship_type": "Ferry",
        "capacity": 120,
        "operator_name": "Konkan Maritime",
        "status": "Active"
    }
]
db.ships.insert_many(ships_list)

print("Seeding voyage schedules...")
schedules_list = [
    {
        "schedule_id": 301,
        "ship_name": "Ocean Paradise",
        "source_port": "Chennai Port",
        "destination_port": "Port Blair",
        "departure_date": "2026-09-10",
        "departure_time": "08:00 AM",
        "arrival_date": "2026-09-12",
        "arrival_time": "04:00 PM",
        "fare": 8500.0
    },
    {
        "schedule_id": 302,
        "ship_name": "Sea Breeze Ferry",
        "source_port": "Gateway of India",
        "destination_port": "Elephanta Caves",
        "departure_date": "2026-09-11",
        "departure_time": "09:00 AM",
        "arrival_date": "2026-09-11",
        "arrival_time": "11:00 AM",
        "fare": 250.0
    },
    {
        "schedule_id": 303,
        "ship_name": "Ganges Queen",
        "source_port": "Varanasi Port",
        "destination_port": "Patna Port",
        "departure_date": "2026-09-12",
        "departure_time": "07:00 AM",
        "arrival_date": "2026-09-13",
        "arrival_time": "06:00 PM",
        "fare": 4500.0
    },
    {
        "schedule_id": 304,
        "ship_name": "Royal Vista",
        "source_port": "Mumbai Port",
        "destination_port": "Goa Port",
        "departure_date": "2026-09-14",
        "departure_time": "05:00 PM",
        "arrival_date": "2026-09-15",
        "arrival_time": "09:00 AM",
        "fare": 6200.0
    },
    {
        "schedule_id": 305,
        "ship_name": "Adonia Yacht",
        "source_port": "Cochin Port",
        "destination_port": "Lakshadweep Port",
        "departure_date": "2026-09-16",
        "departure_time": "10:00 AM",
        "arrival_date": "2026-09-17",
        "arrival_time": "02:00 PM",
        "fare": 15000.0
    },
    {
        "schedule_id": 306,
        "ship_name": "Ocean Paradise",
        "source_port": "Port Blair",
        "destination_port": "Chennai Port",
        "departure_date": "2026-09-18",
        "departure_time": "08:00 AM",
        "arrival_date": "2026-09-20",
        "arrival_time": "04:00 PM",
        "fare": 8000.0
    },
    {
        "schedule_id": 307,
        "ship_name": "Royal Vista",
        "source_port": "Goa Port",
        "destination_port": "Mumbai Port",
        "departure_date": "2026-09-21",
        "departure_time": "05:00 PM",
        "arrival_date": "2026-09-22",
        "arrival_time": "09:00 AM",
        "fare": 6000.0
    },
    {
        "schedule_id": 308,
        "ship_name": "Sindhudurg Express",
        "source_port": "Mumbai Port",
        "destination_port": "Diu Port",
        "departure_date": "2026-09-23",
        "departure_time": "06:00 AM",
        "arrival_date": "2026-09-24",
        "arrival_time": "02:00 PM",
        "fare": 1200.0
    },
    {
        "schedule_id": 309,
        "ship_name": "Adonia Yacht",
        "source_port": "Lakshadweep Port",
        "destination_port": "Cochin Port",
        "departure_date": "2026-09-25",
        "departure_time": "10:00 AM",
        "arrival_date": "2026-09-26",
        "arrival_time": "02:00 PM",
        "fare": 14000.0
    },
    {
        "schedule_id": 310,
        "ship_name": "Sea Breeze Ferry",
        "source_port": "Elephanta Caves",
        "destination_port": "Gateway of India",
        "departure_date": "2026-09-27",
        "departure_time": "09:00 AM",
        "arrival_date": "2026-09-27",
        "arrival_time": "11:00 AM",
        "fare": 250.0
    }
]
db.schedules.insert_many(schedules_list)

print("Seeding test passenger...")
db.passengers.insert_one({
    "passenger_id": 101,
    "full_name": "Rahul Sharma",
    "email": "rahul@gmail.com",
    "phone": "9876543210",
    "nationality": "Indian",
    "passport_number": "A1234567",
    "password": "rahul123"
})

print("Seeding sample booking and payment...")
db.bookings.insert_one({
    "booking_id": 401,
    "passenger_name": "Rahul Sharma",
    "ship_name": "Ocean Paradise",
    "cabin_type": "Deluxe Suite",
    "journey_date": "2026-09-10",
    "source_port": "Chennai Port",
    "destination_port": "Port Blair",
    "total_amount": 17000.0,
    "booking_status": "Confirmed"
})

db.payments.insert_one({
    "payment_id": 501,
    "booking_id": 401,
    "passenger_name": "Rahul Sharma",
    "amount": 17000.0,
    "payment_method": "Credit Card",
    "payment_status": "Success",
    "transaction_id": "TXNSHIP987654321",
    "payment_date": "2026-07-15"
})

print("Database seeding completed successfully for ship_booking_db!")
