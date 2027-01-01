"""
db_utils.py
-----------
Database helper functions for traffic management system
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime
from contextlib import contextmanager


# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'your MySQL username',          # Change to your MySQL username
    'password': 'your MySQL password',          # Change to your MySQL password
    'database': 'your MySQL database name',           # Change to your db name
    'charset': 'utf8mb4'
}

# Helper: decide whether to return HTML (for regular form submits) or JSON (for AJAX)



@contextmanager
def get_db_connection():
    """
    Context manager for database connections
    """
    connection = None
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        yield connection
    except Error as e:
        print(f"Database connection error: {e}")
        raise
    finally:
        if connection and connection.is_connected():
            connection.close()


def get_vehicle_owner(plate_number):
    """
    Get vehicle owner details by plate number
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            query = """
                SELECT 
                    v.id as vehicle_id,
                    v.plate_number,
                    v.vehicle_type,
                    v.vehicle_model,
                    v.color,
                    o.id as owner_id,
                    o.name,
                    o.phone,
                    o.email,
                    o.address
                FROM vehicles v
                INNER JOIN vehicle_owners o ON v.owner_id = o.id
                WHERE v.plate_number = %s
            """
            
            cursor.execute(query, (plate_number,))
            result = cursor.fetchone()
            cursor.close()
            
            return result
            
    except Error as e:
        print(f"Error fetching vehicle owner: {e}")
        return None


def add_violation(plate_number, violation_data):
    """
    Add a new violation record
    
    violation_data should contain:
    - violation_type: str
    - fine_amount: float
    - location: str (optional)
    - image_path: str (optional)
    - plate_image_path: str (optional)
    - detected_text: str (optional)
    - confidence: float (optional)
    """
    try:
        # First check if vehicle exists
        owner_info = get_vehicle_owner(plate_number)
        owner_id = owner_info['owner_id'] if owner_info else None
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            query = """
                INSERT INTO violations 
                (plate_number, owner_id, violation_type, fine_amount, 
                 location, image_path, plate_image_path, detected_text, 
                 confidence, status, violation_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            values = (
                plate_number,
                owner_id,
                violation_data.get('violation_type', 'No Helmet'),
                violation_data.get('fine_amount', 500.00),
                violation_data.get('location', 'Unknown'),
                violation_data.get('image_path'),
                violation_data.get('plate_image_path'),
                violation_data.get('detected_text'),
                violation_data.get('confidence'),
                'pending',
                datetime.now()
            )
            
            cursor.execute(query, values)
            conn.commit()
            
            violation_id = cursor.lastrowid
            cursor.close()
            
            print(f"✅ Violation added: ID {violation_id}, Plate: {plate_number}")
            return violation_id
            
    except Error as e:
        print(f"Error adding violation: {e}")
        return None


def get_violations_by_plate(plate_number, status=None):
    """
    Get all violations for a plate number
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            if status:
                query = """
                    SELECT * FROM violations 
                    WHERE plate_number = %s AND status = %s
                    ORDER BY violation_date DESC
                """
                cursor.execute(query, (plate_number, status))
            else:
                query = """
                    SELECT * FROM violations 
                    WHERE plate_number = %s
                    ORDER BY violation_date DESC
                """
                cursor.execute(query, (plate_number,))
            
            results = cursor.fetchall()
            cursor.close()
            
            return results
            
    except Error as e:
        print(f"Error fetching violations: {e}")
        return []


def get_all_pending_violations():
    """
    Get all pending violations
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            query = """
                SELECT 
                    v.*,
                    o.name as owner_name,
                    o.phone as owner_phone,
                    ve.vehicle_type,
                    ve.vehicle_model
                FROM violations v
                LEFT JOIN vehicle_owners o ON v.owner_id = o.id
                LEFT JOIN vehicles ve ON v.plate_number = ve.plate_number
                WHERE v.status = 'pending'
                ORDER BY v.violation_date DESC
            """
            
            cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()
            
            return results
            
    except Error as e:
        print(f"Error fetching pending violations: {e}")
        return []


def update_violation_status(violation_id, status, paid_date=None):
    """
    Update violation status (pending/paid/cancelled)
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            if paid_date:
                query = """
                    UPDATE violations 
                    SET status = %s, paid_date = %s
                    WHERE id = %s
                """
                cursor.execute(query, (status, paid_date, violation_id))
            else:
                query = """
                    UPDATE violations 
                    SET status = %s
                    WHERE id = %s
                """
                cursor.execute(query, (status, violation_id))
            
            conn.commit()
            cursor.close()
            
            print(f"✅ Violation {violation_id} status updated to: {status}")
            return True
            
    except Error as e:
        print(f"Error updating violation: {e}")
        return False


def get_owner_total_fines(owner_id):
    """
    Get total pending fines for an owner
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            query = """
                SELECT 
                    COUNT(*) as violation_count,
                    SUM(fine_amount) as total_fines
                FROM violations
                WHERE owner_id = %s AND status = 'pending'
            """
            
            cursor.execute(query, (owner_id,))
            result = cursor.fetchone()
            cursor.close()
            
            return result
            
    except Error as e:
        print(f"Error fetching owner fines: {e}")
        return None


def search_vehicles(search_term):
    """
    Search vehicles by plate number or owner name
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            query = """
                SELECT 
                    v.plate_number,
                    v.vehicle_type,
                    v.vehicle_model,
                    o.name as owner_name,
                    o.phone,
                    o.email
                FROM vehicles v
                INNER JOIN vehicle_owners o ON v.owner_id = o.id
                WHERE v.plate_number LIKE %s OR o.name LIKE %s
            """
            
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern, search_pattern))
            results = cursor.fetchall()
            cursor.close()
            
            return results
            
    except Error as e:
        print(f"Error searching vehicles: {e}")
        return []


