import pandas as pd
import random
from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import os
from dotenv import load_dotenv
from math import radians, sin, cos, sqrt, atan2
import joblib
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from sklearn.linear_model import LinearRegression

# Load environment variables from .env file
load_dotenv()

logging.basicConfig(level=logging.DEBUG)
app = Flask(__name__)
CORS(app)

# Load the model
try:
    model = joblib.load("restaurant_recommendation_model.pkl")
    print("✅ โมเดลถูกโหลดแล้ว!")
except Exception as e:
    logging.error(f"เกิดข้อผิดพลาดในการโหลดโมเดล: {e}")
    exit()

# Set up database connection
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

def check_database_connection():
    try:
        with app.app_context():
            db.session.execute(text('SELECT 1'))
            print("✅ Database connection successful!")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        logging.error(f"Database connection failed: {e}")
        exit()

check_database_connection()

def load_provinces():
    provinces = {}
    try:
        with app.app_context():
            result = db.session.execute(text("SELECT id, name, lat, lng FROM provinces")).fetchall()
            for row in result:
                provinces[row.name] = {"id": row.id, "lat": row.lat, "lng": row.lng}
    except Exception as e:
        logging.error(f"เกิดข้อผิดพลาดในการโหลดข้อมูลจังหวัด: {e}")
    return provinces

provinces = load_provinces()

food_item_map = {
    "ไทย": {
        "ส้มตำ": 50,
        "ข้าวเหนียวหมูปิ้ง": 80,
        "ต้มยำกุ้ง": 60,
        "แกงเขียวหวาน": 100,
        "ผัดไทย": 70,
    },
    "ญี่ปุ่น": {
        "ทาโกยากิ": 90,
        "โอเด้ง": 100,
        "ซูชิแซลมอน": 150,
        "ราเมง": 130,
        "ข้าวหน้าปลาไหล": 180,
    },
    "จีน": {
        "เป็ดย่าง": 150,
        "ข้าวมันไก่": 90,
        "บะหมี่เป็ดย่าง": 130,
        "เกี๊ยวน้ำ": 80,
        "หมูหัน": 200,
    },
}

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371
    phi1, phi2 = radians(lat1), radians(lat2)
    dp, dl = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dp / 2) ** 2 + cos(phi1) * cos(phi2) * sin(dl / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

@app.route("/api/recommend", methods=["POST"])
def recommend_restaurant():
    try:
        data = request.get_json(force=True)
        required_keys = ["food_type", "food_item", "adjusted_price", "province_from", "province_to"]
        
        if not all(k in data for k in required_keys):
            logging.error("Missing required keys in the request data.")
            return jsonify({"status": False, "error": "ข้อมูลไม่ครบถ้วน"}), 400

        food_type = data["food_type"]
        food_item = data["food_item"]
        adjusted_price = data["adjusted_price"]
        province_from = data["province_from"]
        province_to = data["province_to"]

        if province_from not in provinces or province_to not in provinces:
            logging.error(f"Invalid province: {province_from} or {province_to}")
            return jsonify({"status": False, "error": "จังหวัดต้นทางหรือปลายทางไม่ถูกต้อง"}), 400

        if food_type not in food_item_map or food_item not in food_item_map[food_type]:
            logging.error(f"Invalid food type or item: {food_type} / {food_item}")
            return jsonify({"status": False, "error": "เมนูอาหารไม่ถูกต้อง"}), 400

        base_price = food_item_map[food_type][food_item]
        if adjusted_price < base_price:
            logging.error(f"Chosen price is less than base price: {adjusted_price} < {base_price}")
            return jsonify({"status": False, "error": f"ราคาต้องไม่ต่ำกว่าราคาพื้นฐาน {base_price} บาท"}), 400

        lat1, lon1 = provinces[province_from]["lat"], provinces[province_from]["lng"]
        lat2, lon2 = provinces[province_to]["lat"], provinces[province_to]["lng"]
        distance_km = haversine_distance(lat1, lon1, lat2, lon2)

        logging.info(f"Adjusted Price: {adjusted_price}, Distance: {distance_km}")

        X_pred = pd.DataFrame({
            "adjusted_price": [adjusted_price],
            "calculated_distance": [distance_km]
        })
        review_score = model.predict(X_pred)[0]

        # Adjust review score
        random_factor = random.uniform(-12, 2)
        distance_factor = random.uniform(0, distance_km / 100)
        review_score = review_score + random_factor + distance_factor
        review_score = round(max(0, min(10, review_score)), 2)
        logging.info(f"Predicted Review Score: {review_score}")

        try:
            with app.app_context():
                insert_sql = text("""
                    INSERT INTO recommendations (
                        food_type, food_item, adjusted_price,
                        province_from_name, province_to_name, calculated_distance, review_score, created_at
                    ) VALUES (
                        :food_type, :food_item, :adjusted_price,
                        :province_from_name, :province_to_name, :calculated_distance, :review_score, NOW()
                    )
                """)
                db.session.execute(insert_sql, {
                    "food_type": food_type,
                    "food_item": food_item,
                    "adjusted_price": adjusted_price,
                    "province_from_name": province_from,
                    "province_to_name": province_to,
                    "calculated_distance": round(distance_km, 2),
                    "review_score": round(review_score, 2)
                })
                db.session.commit()
        except Exception as e:
            logging.error(f"Failed to save data to the database: {e}")
            return jsonify({"status": False, "error": "เกิดข้อผิดพลาดในการบันทึกข้อมูล"}), 500

        return jsonify({
            "status": True,
            "food_type": food_type,
            "food_item": food_item,
            "base_price": base_price,
            "chosen_price": round(adjusted_price, 2),
            "province_from": province_from,
            "province_to": province_to,
            "calculated_distance": round(distance_km, 2),
            "review_score": round(review_score, 2)
        })

    except Exception as e:
        logging.exception("An unexpected error occurred during the recommendation process.")
        return jsonify({"status": False, "error": f"Internal server error: {str(e)}"}), 500

# This line runs the Flask app
if __name__ == "__main__":
    app.run(host="localhost", port=8000, debug=True)
