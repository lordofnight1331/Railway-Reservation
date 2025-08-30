import mysql.connector
from datetime import datetime
pa=input('Enter password of mysql :---->   ')
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=pa,
        database="railway_reservation_db"
    )
# CREATE a new train
def create_train():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW TRAIN ---")
    
    train_number = input("Train Number: ").strip()
    if not train_number:
        print("❌ Train number cannot be empty!")
        return
    
    train_name = input("Train Name: ").strip()
    if not train_name:
        print("❌ Train name cannot be empty!")
        return
    
    source = input("Source Station: ").strip()
    if not source:
        print("❌ Source station cannot be empty!")
        return
    
    destination = input("Destination Station: ").strip()
    if not destination:
        print("❌ Destination station cannot be empty!")
        return
    
    departure_time = input("Departure Time (YYYY-MM-DD HH:MM): ").strip()
    # Simple format check without try-except
    if len(departure_time) != 16 or departure_time[4] != '-' or departure_time[7] != '-' or departure_time[13] != ':':
        print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")
        return
    
    arrival_time = input("Arrival Time (YYYY-MM-DD HH:MM): ").strip()
    if len(arrival_time) != 16 or arrival_time[4] != '-' or arrival_time[7] != '-' or arrival_time[13] != ':':
        print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")
        return
    
    total_seats = input("Total Seats: ").strip()
    if not total_seats.isdigit():
        print("❌ Total seats must be a number!")
        return
    total_seats = int(total_seats)
    
    available_seats = input("Available Seats: ").strip()
    if not available_seats.isdigit():
        print("❌ Available seats must be a number!")
        return
    available_seats = int(available_seats)
    
    cursor.execute("""
    INSERT INTO Trains (train_number, train_name, source, destination, departure_time, arrival_time, total_seats, available_seats)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (train_number, train_name, source, destination, departure_time, arrival_time, total_seats, available_seats))
    
    conn.commit()
    print(f"\n✅ Train '{train_name}' added successfully!")
    cursor.close()
    conn.close()

# READ all trains
def view_trains():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM Trains ORDER BY train_number")
    trains = cursor.fetchall()
    
    print("\n--- ALL TRAINS ---")
    if not trains:
        print("No trains found!")
        return
    
    header = ("Train Number".ljust(12), "Train Name".ljust(25), "Source".ljust(15), 
             "Destination".ljust(15), "Departure".ljust(20), "Arrival", "Seats")
    print(" | ".join(header))
    print("-"*120)
    
    for train in trains:
        print(f"{train['train_number'].ljust(12)} | {train['train_name'].ljust(25)} | {train['source'].ljust(15)} | "
              f"{train['destination'].ljust(15)} | {train['departure_time'].strftime('%d/%m/%Y %H:%M').ljust(20)} | "
              f"{train['arrival_time'].strftime('%d/%m/%Y %H:%M')} | {train['available_seats']}/{train['total_seats']}")

    cursor.close()
    conn.close()

# UPDATE a train
def update_train():
    view_trains()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    train_number = input("\nEnter Train Number to update: ").strip()
    if not train_number:
        print("❌ Train number cannot be empty!")
        return
    
    cursor.execute("SELECT * FROM Trains WHERE train_number = %s", (train_number))
    train = cursor.fetchone()
    
    if not train:
        print("❌ Train not found!")
        return
    
    print("\nCurrent Train Details:")
    view_trains(False)  # Pass False to skip the header
    
    print("\nWhat would you like to update?")
    print("1. Train Name")
    print("2. Source Station") 
    print("3. Destination Station")
    print("4. Departure Time")
    print("5. Arrival Time")
    print("6. Total Seats")
    print("7. Available Seats")
    print("8. Cancel Update")
    
    choice = input("Enter field number to update (1-8): ")
    
    if choice == "8":
        print("❌ Update cancelled!")
        return
    
    field_map = {
        "1": ("train_name", "Enter new train name: ", str, True),
        "2": ("source", "Enter new source station: ", str, True),
        "3": ("destination", "Enter new destination station: ", str, True),
        "4": ("departure_time", "Enter new departure time (YYYY-MM-DD HH:MM): ", str, True),
        "5": ("arrival_time", "Enter new arrival time (YYYY-MM-DD HH:MM): ", str, True),
        "6": ("total_seats", "Enter new total seats: ", int, True),
        "7": ("available_seats", "Enter new available seats: ", int, True)
    }
    
    field_data = field_map.get(choice)
    if not field_data:
        print("❌ Invalid choice!")
        return
    
    field_name, prompt, field_type, required = field_data
    new_value = input(prompt).strip()
    
    # Validate input based on field type
    if required and not new_value:
        print(f"❌ {field_name.replace('_', ' ').title()} cannot be empty!")
        return
    
    if field_type == int and not new_value.isdigit():
        print(f"❌ {field_name.replace('_', ' ').title()} must be a number!")
        return
    
    if "time" in field_name and (len(new_value) != 16 or new_value[4] != '-' or new_value[7] != '-' or new_value[13] != ':'):
        print("❌ Invalid datetime format! Use YYYY-MM-DD HH:MM")
        return
    
    if field_type == int:
        new_value = int(new_value)
    
    cursor.execute(f"UPDATE Trains SET {field_name} = %s WHERE train_number = %s", (new_value, train_number))
    conn.commit()
    print(f"✅ Train {field_name.replace('_', ' ')} updated successfully!")
    cursor.close()
    conn.close()

# DELETE a train
def delete_train():
    view_trains()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    train_number = input("\nEnter Train Number to delete: ").strip()
    if not train_number:
        print("❌ Train number cannot be empty!")
        return
    
    cursor.execute("SELECT * FROM Trains WHERE train_number = %s", (train_number,))
    train = cursor.fetchone()
    
    if not train:
        print("❌ Train not found!")
        return
    
    confirm = input(f"Are you sure you want to delete train {train['train_number']} - {train['train_name']}? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Trains WHERE train_number = %s", (train_number,))
    conn.commit()
    print("✅ Train deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def train_menu():
    while True:
        print("\n🚂 TRAIN MANAGEMENT SYSTEM")
        print("1. Add New Train")
        print("2. View All Trains")
        print("3. Update Train")
        print("4. Delete Train")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_train()
        elif choice == "2":
            view_trains()
        elif choice == "3":
            update_train()
        elif choice == "4":
            delete_train() 
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

# CREATE a new station
def create_station():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW STATION ---")
    
    station_name = input("Station Name: ").strip()
    if not station_name:
        print("❌ Station name cannot be empty!")
        return
    
    location = input("Location (City/State): ").strip()
    if not location:
        print("❌ Location cannot be empty!")
        return
    
    code = input("Station Code (3-5 letters): ").strip().upper()
    if len(code) < 3 or len(code) > 5 or not code.isalpha():
        print("❌ Station code must be 3-5 letters!")
        return
    
    cursor.execute("""
    INSERT INTO Stations (station_name, location, code)
    VALUES (%s, %s, %s)
    """, (station_name, location, code))
    
    conn.commit()
    print(f"\n✅ Station '{station_name}' added successfully with code {code}!")
    cursor.close()
    conn.close()

# READ all stations
def view_stations():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM Stations ORDER BY station_name")
    stations = cursor.fetchall()
    
    print("\n--- ALL STATIONS ---")
    if not stations:
        print("No stations found!")
        return
    
    print("\nID  | Station Name".ljust(25) + " | Location".ljust(20) + " | Code".ljust(6) + " | Created On")
    print("-"*80)
    for station in stations:
        print(f"{str(station['station_id']).ljust(4)} | {station['station_name'].ljust(23)} | {station['location'].ljust(18)} | {station['code'].ljust(4)} | {station['created_at'].strftime('%d/%m/%Y')}")

    cursor.close()
    conn.close()

# UPDATE a station
def update_station():
    view_stations()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    station_id = input("\nEnter Station ID to update: ").strip()
    if not station_id.isdigit():
        print("❌ Station ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Stations WHERE station_id = %s", (station_id,))
    station = cursor.fetchone()
    
    if not station:
        print("❌ Station not found!")
        return
    
    print("\nCurrent Station Details:")
    print(f"1. Station Name: {station['station_name']}")
    print(f"2. Location: {station['location']}")
    print(f"3. Code: {station['code']}")
    
    field = input("\nWhich field to update? (1-3 or 'cancel' to abort): ").strip().lower()
    
    if field == "cancel":
        print("❌ Update cancelled!")
        return
    
    if field == "1":
        new_value = input("Enter new station name: ").strip()
        if not new_value:
            print("❌ Station name cannot be empty!")
            return
        cursor.execute("UPDATE Stations SET station_name = %s WHERE station_id = %s", (new_value, station_id))
    elif field == "2":
        new_value = input("Enter new location: ").strip()
        if not new_value:
            print("❌ Location cannot be empty!")
            return
        cursor.execute("UPDATE Stations SET location = %s WHERE station_id = %s", (new_value, station_id))
    elif field == "3":
        new_value = input("Enter new station code (3-5 letters): ").strip().upper()
        if len(new_value) < 3 or len(new_value) > 5 or not new_value.isalpha():
            print("❌ Station code must be 3-5 letters!")
            return
        cursor.execute("UPDATE Stations SET code = %s WHERE station_id = %s", (new_value, station_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Station updated successfully!")
    cursor.close()
    conn.close()

# DELETE a station
def delete_station():
    view_stations()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    station_id = input("\nEnter Station ID to delete: ").strip()
    if not station_id.isdigit():
        print("❌ Station ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Stations WHERE station_id = %s", (station_id,))
    station = cursor.fetchone()
    
    if not station:
        print("❌ Station not found!")
        return
    
    # Check if station is used in any routes
    cursor.execute("SELECT COUNT(*) as route_count FROM Routes WHERE station_id = %s", (station_id,))
    route_count = cursor.fetchone()['route_count']
    
    if route_count > 0:
        print(f"❌ Cannot delete! Station is used in {route_count} route(s)")
        return
    
    confirm = input(f"Are you sure you want to delete {station['station_name']} ({station['code']})? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Stations WHERE station_id = %s", (station_id,))
    conn.commit()
    print("✅ Station deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def station_menu():
    while True:
        print("\n🚉 STATION MANAGEMENT SYSTEM")
        print("1. Add New Station")
        print("2. View All Stations")
        print("3. Update Station")
        print("4. Delete Station")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_station()
        elif choice == "2":
            view_stations()
        elif choice == "3":
            update_station()
        elif choice == "4":
            delete_station()
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

# CREATE a new passenger
def create_passenger():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW PASSENGER ---")
    
    first_name = input("First Name: ").strip()
    if not first_name or len(first_name) > 50:
        print("❌ First name is required and must be under 50 characters")
        return
    
    last_name = input("Last Name: ").strip()
    if not last_name or len(last_name) > 50:
        print("❌ Last name is required and must be under 50 characters")
        return
    
    age = input("Age (optional): ").strip()
    if age and (not age.isdigit() or int(age) < 0 or int(age) > 120):
        print("❌ Age must be between 0-120 if provided")
        return
    age = int(age) if age else None
    
    gender = input("Gender (M/F/O - optional): ").strip().upper()
    if gender and gender not in ['M', 'F', 'O']:
        print("❌ Gender must be M, F, or O if provided")
        return
    gender = gender if gender else None
    
    phone = input("Phone Number (optional): ").strip()
    if phone and (len(phone) > 15 or not phone.replace('+', '').replace(' ', '').isdigit()):
        print("❌ Phone must contain only numbers and be under 15 characters")
        return
    
    email = input("Email (optional): ").strip()
    if email:
        if len(email) > 100:
            print("❌ Email must be under 100 characters")
            return
        if '@' not in email or '.' not in email:
            print("❌ Email format is invalid (must contain @ and .)")
            return
    
    cursor.execute("""
    INSERT INTO Passengers (first_name, last_name, age, gender, phone_number, email)
    VALUES (%s, %s, %s, %s, %s, %s)
    """, (first_name, last_name, age, gender, phone, email))
    
    conn.commit()
    print(f"\n✅ Passenger '{first_name} {last_name}' added successfully!")
    cursor.close()
    conn.close()

# READ all passengers
def view_passengers():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT passenger_id, first_name, last_name, 
           IFNULL(age, 'N/A') as age_display,
           IFNULL(gender, 'N/A') as gender_display,
           IFNULL(phone_number, 'N/A') as phone,
           IFNULL(email, 'N/A') as email,
           created_at
    FROM Passengers 
    ORDER BY last_name, first_name
    """)
    
    passengers = cursor.fetchall()
    
    print("\n--- ALL PASSENGERS ---")
    if not passengers:
        print("No passengers found!")
        return
    
    print("\nID  | Name".ljust(25) + " | Age".ljust(5) + " | Gender | Phone".ljust(15) + " | Email".ljust(25) + " | Registered On")
    print("-"*100)
    for p in passengers:
        print(f"{str(p['passenger_id']).ljust(4)} | {p['first_name']} {p['last_name'].ljust(18)} | "
              f"{str(p['age_display']).ljust(3)} | {p['gender_display'].ljust(6)} | "
              f"{p['phone'].ljust(13)} | {p['email'].ljust(23)} | "
              f"{p['created_at'].strftime('%d/%m/%Y')}")

    cursor.close()
    conn.close()

# UPDATE a passenger
def update_passenger():
    view_passengers()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    passenger_id = input("\nEnter Passenger ID to update: ").strip()
    if not passenger_id.isdigit():
        print("❌ Passenger ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Passengers WHERE passenger_id = %s", (passenger_id,))
    passenger = cursor.fetchone()
    
    if not passenger:
        print("❌ Passenger not found!")
        return
    
    print("\nCurrent Passenger Details:")
    print(f"1. First Name: {passenger['first_name']}")
    print(f"2. Last Name: {passenger['last_name']}")
    print(f"3. Age: {passenger['age'] if passenger['age'] else 'N/A'}")
    print(f"4. Gender: {passenger['gender'] if passenger['gender'] else 'N/A'}")
    print(f"5. Phone: {passenger['phone_number'] if passenger['phone_number'] else 'N/A'}")
    print(f"6. Email: {passenger['email'] if passenger['email'] else 'N/A'}")
    print("7. Cancel Update")
    
    choice = input("\nWhich field to update (1-7): ")
    if choice == "7":
        print("❌ Update cancelled!")
        return
    
    if choice == "1":
        new_val = input("Enter new first name: ").strip()
        if not new_val or len(new_val) > 50:
            print("❌ First name is required and must be under 50 characters")
            return
        cursor.execute("UPDATE Passengers SET first_name = %s WHERE passenger_id = %s", (new_val, passenger_id))
    elif choice == "2":
        new_val = input("Enter new last name: ").strip()
        if not new_val or len(new_val) > 50:
            print("❌ Last name is required and must be under 50 characters")
            return
        cursor.execute("UPDATE Passengers SET last_name = %s WHERE passenger_id = %s", (new_val, passenger_id))
    elif choice == "3":
        new_val = input("Enter new age (blank to clear): ").strip()
        if new_val:
            if not new_val.isdigit() or int(new_val) < 0 or int(new_val) > 120:
                print("❌ Age must be between 0-120")
                return
            cursor.execute("UPDATE Passengers SET age = %s WHERE passenger_id = %s", (int(new_val), passenger_id))
        else:
            cursor.execute("UPDATE Passengers SET age = NULL WHERE passenger_id = %s", (passenger_id,))
    elif choice == "4":
        new_val = input("Enter new gender (M/F/O, blank to clear): ").strip().upper()
        if new_val:
            if new_val not in ['M', 'F', 'O']:
                print("❌ Gender must be M, F, or O")
                return
            cursor.execute("UPDATE Passengers SET gender = %s WHERE passenger_id = %s", (new_val, passenger_id))
        else:
            cursor.execute("UPDATE Passengers SET gender = NULL WHERE passenger_id = %s", (passenger_id,))
    elif choice == "5":
        new_val = input("Enter new phone (blank to clear): ").strip()
        if new_val:
            if len(new_val) > 15 or not new_val.replace('+', '').replace(' ', '').isdigit():
                print("❌ Phone must contain only numbers and be under 15 characters")
                return
            cursor.execute("UPDATE Passengers SET phone_number = %s WHERE passenger_id = %s", (new_val, passenger_id))
        else:
            cursor.execute("UPDATE Passengers SET phone_number = NULL WHERE passenger_id = %s", (passenger_id,))
    elif choice == "6":
        new_val = input("Enter new email (blank to clear): ").strip()
        if new_val:
            if len(new_val) > 100:
                print("❌ Email must be under 100 characters")
                return
            if '@' not in new_val or '.' not in new_val:
                print("❌ Email format is invalid (must contain @ and .)")
                return
            cursor.execute("UPDATE Passengers SET email = %s WHERE passenger_id = %s", (new_val, passenger_id))
        else:
            cursor.execute("UPDATE Passengers SET email = NULL WHERE passenger_id = %s", (passenger_id,))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Passenger updated successfully!")
    cursor.close()
    conn.close()

# DELETE a passenger
def delete_passenger():
    view_passengers()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    passenger_id = input("\nEnter Passenger ID to delete: ").strip()
    if not passenger_id.isdigit():
        print("❌ Passenger ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Passengers WHERE passenger_id = %s", (passenger_id,))
    passenger = cursor.fetchone()
    
    if not passenger:
        print("❌ Passenger not found!")
        return
    
    # Check for existing bookings
    cursor.execute("SELECT COUNT(*) as bookings FROM Bookings WHERE passenger_id = %s", (passenger_id,))
    booking_count = cursor.fetchone()['bookings']
    
    if booking_count > 0:
        print(f"❌ Cannot delete! Passenger has {booking_count} active booking(s)")
        return
    
    confirm = input(f"Delete passenger {passenger['first_name']} {passenger['last_name']} (ID: {passenger_id})? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Passengers WHERE passenger_id = %s", (passenger_id,))
    conn.commit()
    print("✅ Passenger deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def passenger_menu():
    while True:
        print("\n👥 PASSENGER MANAGEMENT SYSTEM")
        print("1. Add New Passenger")
        print("2. View All Passengers")
        print("3. Update Passenger")
        print("4. Delete Passenger")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_passenger()
        elif choice == "2":
            view_passengers()
        elif choice == "3":
            update_passenger()
        elif choice == "4":
            delete_passenger()
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

# CREATE a new train schedule
def create_train_schedule():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW TRAIN SCHEDULE ---")
    
    train_id = input("Train ID: ").strip()
    if not train_id.isdigit():
        print("❌ Train ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (train_id,))
    train = cursor.fetchone()
    if not train:
        print("❌ Train not found!")
        return
    
    day_of_week = input("Day of Week (Monday-Sunday): ").strip().capitalize()
    if day_of_week not in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']:
        print("❌ Day of week must be a valid day (Monday-Sunday)!")
        return
    
    departure_time = input("Departure Time (HH:MM): ").strip()
    if len(departure_time) != 5 or departure_time[2] != ':' or not (departure_time[:2].isdigit() and departure_time[3:].isdigit()):
        print("❌ Invalid time format! Use HH:MM")
        return
    
    arrival_time = input("Arrival Time (HH:MM): ").strip()
    if len(arrival_time) != 5 or arrival_time[2] != ':' or not (arrival_time[:2].isdigit() and arrival_time[3:].isdigit()):
        print("❌ Invalid time format! Use HH:MM")
        return
    
    cursor.execute("""
    INSERT INTO Train_Schedules (train_id, day_of_week, departure_time, arrival_time)
    VALUES (%s, %s, %s, %s)
    """, (train_id, day_of_week, departure_time, arrival_time))
    
    conn.commit()
    print(f"\n✅ Train schedule for train ID {train_id} added successfully!")
    cursor.close()
    conn.close()

# READ all train schedules
def view_train_schedules():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT ts.schedule_id, t.train_number, ts.day_of_week, ts.departure_time, ts.arrival_time
    FROM Train_Schedules ts
    JOIN Trains t ON ts.train_id = t.train_id
    ORDER BY ts.schedule_id
    """)
    
    schedules = cursor.fetchall()
    
    print("\n--- ALL TRAIN SCHEDULES ---")
    if not schedules:
        print("No train schedules found!")
        return
    
    print("\nSchedule ID | Train Number | Day of Week | Departure | Arrival")
    print("-"*70)
    for schedule in schedules:
        print(f"{schedule['schedule_id']} | {schedule['train_number']} | {schedule['day_of_week']} | "
              f"{schedule['departure_time']} | {schedule['arrival_time']}")

    cursor.close()
    conn.close()

# UPDATE a train schedule
def update_train_schedule():
    view_train_schedules()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    schedule_id = input("\nEnter Schedule ID to update: ").strip()
    if not schedule_id.isdigit():
        print("❌ Schedule ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Train_Schedules WHERE schedule_id = %s", (schedule_id,))
    schedule = cursor.fetchone()
    
    if not schedule:
        print("❌ Schedule not found!")
        return
    
    print("\nCurrent Schedule Details:")
    print(f"1. Train ID: {schedule['train_id']}")
    print(f"2. Day of Week: {schedule['day_of_week']}")
    print(f"3. Departure Time: {schedule['departure_time']}")
    print(f"4. Arrival Time: {schedule['arrival_time']}")
    print("5. Cancel Update")
    
    choice = input("\nWhich field to update (1-5): ")
    if choice == "5":
        print("❌ Update cancelled!")
        return
    
    if choice == "1":
        new_train_id = input("Enter new Train ID: ").strip()
        if not new_train_id.isdigit():
            print("❌ Train ID must be a number!")
            return
        cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (new_train_id,))
        if not cursor.fetchone():
            print("❌ Train not found!")
            return
        cursor.execute("UPDATE Train_Schedules SET train_id = %s WHERE schedule_id = %s", (new_train_id, schedule_id))
    elif choice == "2":
        new_day = input("Enter new Day of Week (Monday-Sunday): ").strip().capitalize()
        if new_day not in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']:
            print("❌ Day of week must be a valid day (Monday-Sunday)!")
            return
        cursor.execute("UPDATE Train_Schedules SET day_of_week = %s WHERE schedule_id = %s", (new_day, schedule_id))
    elif choice == "3":
        new_departure_time = input("Enter new Departure Time (HH:MM): ").strip()
        if len(new_departure_time) != 5 or new_departure_time[2] != ':' or not (new_departure_time[:2].isdigit() and new_departure_time[3:].isdigit()):
            print("❌ Invalid time format! Use HH:MM")
            return
        cursor.execute("UPDATE Train_Schedules SET departure_time = %s WHERE schedule_id = %s", (new_departure_time, schedule_id))
    elif choice == "4":
        new_arrival_time = input("Enter new Arrival Time (HH:MM): ").strip()
        if len(new_arrival_time) != 5 or new_arrival_time[2] != ':' or not (new_arrival_time[:2].isdigit() and new_arrival_time[3:].isdigit()):
            print("❌ Invalid time format! Use HH:MM")
            return
        cursor.execute("UPDATE Train_Schedules SET arrival_time = %s WHERE schedule_id = %s", (new_arrival_time, schedule_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Train schedule updated successfully!")
    cursor.close()
    conn.close()

# DELETE a train schedule
def delete_train_schedule():
    view_train_schedules()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    schedule_id = input("\nEnter Schedule ID to delete: ").strip()
    if not schedule_id.isdigit():
        print("❌ Schedule ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Train_Schedules WHERE schedule_id = %s", (schedule_id,))
    schedule = cursor.fetchone()
    
    if not schedule:
        print("❌ Schedule not found!")
        return
    
    confirm = input(f"Are you sure you want to delete schedule ID {schedule_id}? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Train_Schedules WHERE schedule_id = %s", (schedule_id,))
    conn.commit()
    print("✅ Train schedule deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def train_schedule_menu():
    while True:
        print("\n🗓️ TRAIN SCHEDULE MANAGEMENT SYSTEM")
        print("1. Add New Train Schedule")
        print("2. View All Train Schedules")
        print("3. Update Train Schedule")
        print("4. Delete Train Schedule")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_train_schedule()
        elif choice == "2":
            view_train_schedules()
        elif choice == "3":
            update_train_schedule()
        elif choice == "4":
            delete_train_schedule()
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

# CREATE a new route
def create_route():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW ROUTE ---")
    
    train_id = input("Train ID: ").strip()
    if not train_id.isdigit():
        print("❌ Train ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (train_id,))
    train = cursor.fetchone()
    if not train:
        print("❌ Train not found!")
        return
    
    station_id = input("Station ID: ").strip()
    if not station_id.isdigit():
        print("❌ Station ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Stations WHERE station_id = %s", (station_id,))
    station = cursor.fetchone()
    if not station:
        print("❌ Station not found!")
        return
    
    sequence_number = input("Sequence Number: ").strip()
    if not sequence_number.isdigit():
        print("❌ Sequence number must be a number!")
        return
    
    arrival_time = input("Arrival Time (HH:MM, optional): ").strip()
    if arrival_time and (len(arrival_time) != 5 or arrival_time[2] != ':' or not (arrival_time[:2].isdigit() and arrival_time[3:].isdigit())):
        print("❌ Invalid time format! Use HH:MM")
        return
    
    departure_time = input("Departure Time (HH:MM, optional): ").strip()
    if departure_time and (len(departure_time) != 5 or departure_time[2] != ':' or not (departure_time[:2].isdigit() and departure_time[3:].isdigit())):
        print("❌ Invalid time format! Use HH:MM")
        return
    
    halt_duration = input("Halt Duration (in minutes, optional): ").strip()
    if halt_duration and (not halt_duration.isdigit() or int(halt_duration) < 0):
        print("❌ Halt duration must be a non-negative number!")
        return
    
    distance_from_source = input("Distance from Source (in km, optional): ").strip()
    if distance_from_source and (not distance_from_source.isdigit() or int(distance_from_source) < 0):
        print("❌ Distance must be a non-negative number!")
        return
    
    cursor.execute("""
    INSERT INTO Routes (train_id, station_id, sequence_number, arrival_time, departure_time, halt_duration, distance_from_source)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (train_id, station_id, sequence_number, arrival_time or None, departure_time or None, int(halt_duration) if halt_duration else None, int(distance_from_source) if distance_from_source else None))
    
    conn.commit()
    print(f"\n✅ Route for train ID {train_id} added successfully!")
    cursor.close()
    conn.close()

# READ all routes
def view_routes():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT r.route_id, t.train_number, s.station_name, r.sequence_number, r.arrival_time, r.departure_time, r.halt_duration, r.distance_from_source
    FROM Routes r
    JOIN Trains t ON r.train_id = t.train_id
    JOIN Stations s ON r.station_id = s.station_id
    ORDER BY r.sequence_number
    """)
    
    routes = cursor.fetchall()
    
    print("\n--- ALL ROUTES ---")
    if not routes:
        print("No routes found!")
        return
    
    print("\nRoute ID | Train Number | Station Name | Sequence | Arrival | Departure | Halt Duration | Distance")
    print("-"*90)
    for route in routes:
        print(f"{route['route_id']} | {route['train_number']} | {route['station_name']} | "
              f"{route['sequence_number']} | {route['arrival_time'] or 'N/A'} | "
              f"{route['departure_time'] or 'N/A'} | {route['halt_duration'] or 0} min | "
              f"{route['distance_from_source'] or 0} km")

    cursor.close()
    conn.close()

# UPDATE a route
def update_route():
    view_routes()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    route_id = input("\nEnter Route ID to update: ").strip()
    if not route_id.isdigit():
        print("❌ Route ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Routes WHERE route_id = %s", (route_id,))
    route = cursor.fetchone()
    
    if not route:
        print("❌ Route not found!")
        return
    
    print("\nCurrent Route Details:")
    print(f"1. Train ID: {route['train_id']}")
    print(f"2. Station ID: {route['station_id']}")
    print(f"3. Sequence Number: {route['sequence_number']}")
    print(f"4. Arrival Time: {route['arrival_time'] or 'N/A'}")
    print(f"5. Departure Time: {route['departure_time'] or 'N/A'}")
    print(f"6. Halt Duration: {route['halt_duration'] or 0} min")
    print(f"7. Distance from Source: {route['distance_from_source'] or 0} km")
    print("8. Cancel Update")
    
    choice = input("\nWhich field to update (1-8): ")
    if choice == "8":
        print("❌ Update cancelled!")
        return
    
    if choice == "1":
        new_train_id = input("Enter new Train ID: ").strip()
        if not new_train_id.isdigit():
            print("❌ Train ID must be a number!")
            return
        cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (new_train_id,))
        if not cursor.fetchone():
            print("❌ Train not found!")
            return
        cursor.execute("UPDATE Routes SET train_id = %s WHERE route_id = %s", (new_train_id, route_id))
    elif choice == "2":
        new_station_id = input("Enter new Station ID: ").strip()
        if not new_station_id.isdigit():
            print("❌ Station ID must be a number!")
            return
        cursor.execute("SELECT * FROM Stations WHERE station_id = %s", (new_station_id,))
        if not cursor.fetchone():
            print("❌ Station not found!")
            return
        cursor.execute("UPDATE Routes SET station_id = %s WHERE route_id = %s", (new_station_id, route_id))
    elif choice == "3":
        new_sequence_number = input("Enter new Sequence Number: ").strip()
        if not new_sequence_number.isdigit():
            print("❌ Sequence number must be a number!")
            return
        cursor.execute("UPDATE Routes SET sequence_number = %s WHERE route_id = %s", (new_sequence_number, route_id))
    elif choice == "4":
        new_arrival_time = input("Enter new Arrival Time (HH:MM): ").strip()
        if new_arrival_time and (len(new_arrival_time) != 5 or new_arrival_time[2] != ':' or not (new_arrival_time[:2].isdigit() and new_arrival_time[3:].isdigit())):
            print("❌ Invalid time format! Use HH:MM")
            return
        cursor.execute("UPDATE Routes SET arrival_time = %s WHERE route_id = %s", (new_arrival_time or None, route_id))
    elif choice == "5":
        new_departure_time = input("Enter new Departure Time (HH:MM): ").strip()
        if new_departure_time and (len(new_departure_time) != 5 or new_departure_time[2] != ':' or not (new_departure_time[:2].isdigit() and new_departure_time[3:].isdigit())):
            print("❌ Invalid time format! Use HH:MM")
            return
        cursor.execute("UPDATE Routes SET departure_time = %s WHERE route_id = %s", (new_departure_time or None, route_id))
    elif choice == "6":
        new_halt_duration = input("Enter new Halt Duration (in minutes): ").strip()
        if new_halt_duration and (not new_halt_duration.isdigit() or int(new_halt_duration) < 0):
            print("❌ Halt duration must be a non-negative number!")
            return
        cursor.execute("UPDATE Routes SET halt_duration = %s WHERE route_id = %s", (int(new_halt_duration) if new_halt_duration else None, route_id))
    elif choice == "7":
        new_distance_from_source = input("Enter new Distance from Source (in km): ").strip()
        if new_distance_from_source and (not new_distance_from_source.isdigit() or int(new_distance_from_source) < 0):
            print("❌ Distance must be a non-negative number!")
            return
        cursor.execute("UPDATE Routes SET distance_from_source = %s WHERE route_id = %s", (int(new_distance_from_source) if new_distance_from_source else None, route_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Route updated successfully!")
    cursor.close()
    conn.close()

# DELETE a route
def delete_route():
    view_routes()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    route_id = input("\nEnter Route ID to delete: ").strip()
    if not route_id.isdigit():
        print("❌ Route ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Routes WHERE route_id = %s", (route_id,))
    route = cursor.fetchone()
    
    if not route:
        print("❌ Route not found!")
        return
    
    confirm = input(f"Are you sure you want to delete route ID {route_id}? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Routes WHERE route_id = %s", (route_id,))
    conn.commit()
    print("✅ Route deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def route_menu():
    while True:
        print("\n🛤️ ROUTE MANAGEMENT SYSTEM")
        print("1. Add New Route")
        print("2. View All Routes")
        print("3. Update Route")
        print("4. Delete Route")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_route()
        elif choice == "2":
            view_routes()
        elif choice == "3":
            update_route()
        elif choice == "4":
            delete_route()
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

# CREATE a new seat
def create_seat():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n--- ADD NEW SEAT ---")
    
    train_id = input("Train ID: ").strip()
    if not train_id.isdigit():
        print("❌ Train ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (train_id,))
    train = cursor.fetchone()
    if not train:
        print("❌ Train not found!")
        return
    
    seat_number = input("Seat Number: ").strip()
    if not seat_number:
        print("❌ Seat number cannot be empty!")
        return
    
    seat_class = input("Seat Class (Sleeper, AC1, AC2, AC3, General): ").strip()
    if seat_class not in ['Sleeper', 'AC1', 'AC2', 'AC3', 'General']:
        print("❌ Invalid seat class! Must be one of: Sleeper, AC1, AC2, AC3, General.")
        return
    
    cursor.execute("""
    INSERT INTO Seats (train_id, seat_number, seat_class)
    VALUES (%s, %s, %s)
    """, (train_id, seat_number, seat_class))
    
    conn.commit()
    print(f"\n✅ Seat {seat_number} for train ID {train_id} added successfully!")
    cursor.close()
    conn.close()

# READ all seats
def view_seats():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
    SELECT s.seat_id, t.train_number, s.seat_number, s.seat_class, s.is_booked
    FROM Seats s
    JOIN Trains t ON s.train_id = t.train_id
    ORDER BY s.train_id, s.seat_number
    """)
    
    seats = cursor.fetchall()
    
    print("\n--- ALL SEATS ---")
    if not seats:
        print("No seats found!")
        return
    
    print("\nSeat ID | Train Number | Seat Number | Seat Class | Is Booked")
    print("-"*70)
    for seat in seats:
        print(f"{seat['seat_id']} | {seat['train_number']} | {seat['seat_number']} | "
              f"{seat['seat_class']} | {'Yes' if seat['is_booked'] else 'No'}")

    cursor.close()
    conn.close()

# UPDATE a seat
def update_seat():
    view_seats()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    seat_id = input("\nEnter Seat ID to update: ").strip()
    if not seat_id.isdigit():
        print("❌ Seat ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Seats WHERE seat_id = %s", (seat_id,))
    seat = cursor.fetchone()
    
    if not seat:
        print("❌ Seat not found!")
        return
    
    print("\nCurrent Seat Details:")
    print(f"1. Train ID: {seat['train_id']}")
    print(f"2. Seat Number: {seat['seat_number']}")
    print(f"3. Seat Class: {seat['seat_class']}")
    print(f"4. Is Booked: {'Yes' if seat['is_booked'] else 'No'}")
    print("5. Cancel Update")
    
    choice = input("\nWhich field to update (1-5): ")
    if choice == "5":
        print("❌ Update cancelled!")
        return
    
    if choice == "1":
        new_train_id = input("Enter new Train ID: ").strip()
        if not new_train_id.isdigit():
            print("❌ Train ID must be a number!")
            return
        cursor.execute("SELECT * FROM Trains WHERE train_id = %s", (new_train_id,))
        if not cursor.fetchone():
            print("❌ Train not found!")
            return
        cursor.execute("UPDATE Seats SET train_id = %s WHERE seat_id = %s", (new_train_id, seat_id))
    elif choice == "2":
        new_seat_number = input("Enter new Seat Number: ").strip()
        if not new_seat_number:
            print("❌ Seat number cannot be empty!")
            return
        cursor.execute("UPDATE Seats SET seat_number = %s WHERE seat_id = %s", (new_seat_number, seat_id))
    elif choice == "3":
        new_seat_class = input("Enter new Seat Class (Sleeper, AC1, AC2, AC3, General): ").strip()
        if new_seat_class not in ['Sleeper', 'AC1', 'AC2', 'AC3', 'General']:
            print("❌ Invalid seat class! Must be one of: Sleeper, AC1, AC2, AC3, General.")
            return
        cursor.execute("UPDATE Seats SET seat_class = %s WHERE seat_id = %s", (new_seat_class, seat_id))
    elif choice == "4":
        new_is_booked = input("Is Booked (y/n): ").strip().lower()
        if new_is_booked not in ['y', 'n']:
            print("❌ Invalid input! Must be 'y' or 'n'.")
            return
        cursor.execute("UPDATE Seats SET is_booked = %s WHERE seat_id = %s", (new_is_booked == 'y', seat_id))
    else:
        print("❌ Invalid choice!")
        return
    
    conn.commit()
    print("✅ Seat updated successfully!")
    cursor.close()
    conn.close()

# DELETE a seat
def delete_seat():
    view_seats()
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    
    seat_id = input("\nEnter Seat ID to delete: ").strip()
    if not seat_id.isdigit():
        print("❌ Seat ID must be a number!")
        return
    
    cursor.execute("SELECT * FROM Seats WHERE seat_id = %s", (seat_id,))
    seat = cursor.fetchone()
    
    if not seat:
        print("❌ Seat not found!")
        return
    
    confirm = input(f"Are you sure you want to delete seat ID {seat_id}? (y/n): ").lower()
    if confirm != 'y':
        print("❌ Deletion cancelled!")
        return
    
    cursor.execute("DELETE FROM Seats WHERE seat_id = %s", (seat_id,))
    conn.commit()
    print("✅ Seat deleted successfully!")
    cursor.close()
    conn.close()

# Menu system
def seat_menu():
    while True:
        print("\n🛋️ SEAT MANAGEMENT SYSTEM")
        print("1. Add New Seat")
        print("2. View All Seats")
        print("3. Update Seat")
        print("4. Delete Seat")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            create_seat()
        elif choice == "2":
            view_seats()
        elif choice == "3":
            update_seat()
        elif choice == "4":
            delete_seat()
        elif choice == "5":
            print("\nReturning to main menu...")
            break
        else:
            print("❌ Invalid choice! Please enter 1-5")
        
        input("\nPress Enter to continue...")

def main_menu():
    while True:
        print('\n 📚 Railway MANAGEMENT SYSTEM')
        print('1. Trains')
        print('2. Stations')
        print('3. Passangers')
        print('4. Trains Schedule')
        print('5. Routes')
        print('6. Seats')
        print('7. Exit')
        choice = input("Enter your choice (1-7): ")
        
        if choice == "1":
            train_menu()
        elif choice == "2":
            station_menu()
        elif choice == "3":
            passenger_menu()
        elif choice == "4":
            train_schedule_menu()
        elif choice == "5":
            route_menu()
        elif choice == "6":
            seat_menu()
        elif choice == "7":
            print("\nThank you for using Railway Management System!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

main_menu()
