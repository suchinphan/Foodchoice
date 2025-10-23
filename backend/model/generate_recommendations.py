import pandas as pd
import numpy as np
from math import radians, cos, sin, asin, sqrt
import random
 
# ข้อมูลจังหวัด (77 จังหวัด) พร้อมละติจูดและลองจิจูด
provinces = [
    {"name": "กรุงเทพมหานคร", "lat": 13.7563, "lng": 100.5018},
    {"name": "กระบี่", "lat": 8.0995, "lng": 98.9085},
    {"name": "กาญจนบุรี", "lat": 14.0229, "lng": 99.5321},
    {"name": "กาฬสินธุ์", "lat": 15.5050, "lng": 103.5002},
    {"name": "กำแพงเพชร", "lat": 16.4802, "lng": 99.5190},
    {"name": "ขอนแก่น", "lat": 16.4346, "lng": 102.8350},
    {"name": "จันทบุรี", "lat": 12.6100, "lng": 102.1055},
    {"name": "ฉะเชิงเทรา", "lat": 13.7048, "lng": 101.0295},
    {"name": "ชลบุรี", "lat": 12.9210, "lng": 100.9267},
    {"name": "ชัยนาท", "lat": 14.6996, "lng": 100.1304},
    {"name": "ชัยภูมิ", "lat": 15.8055, "lng": 102.0337},
    {"name": "ชุมพร", "lat": 10.4985, "lng": 99.1913},
    {"name": "เชียงใหม่", "lat": 18.7903, "lng": 98.9817},
    {"name": "เชียงราย", "lat": 19.9123, "lng": 99.8176},
    {"name": "ตรัง", "lat": 7.5536, "lng": 99.6103},
    {"name": "ตราด", "lat": 12.2562, "lng": 102.4872},
    {"name": "นครนายก", "lat": 14.0907, "lng": 101.2687},
    {"name": "นครปฐม", "lat": 13.8196, "lng": 100.0375},
    {"name": "นครราชสีมา", "lat": 15.0021, "lng": 102.0314},
    {"name": "นครศรีธรรมราช", "lat": 8.4321, "lng": 99.9611},
    {"name": "นราธิวาส", "lat": 6.4261, "lng": 101.8216},
    {"name": "หนองคาย", "lat": 17.8685, "lng": 102.7381},
    {"name": "หนองบัวลำภู", "lat": 17.1829, "lng": 102.3669},
    {"name": "บุรีรัมย์", "lat": 14.9985, "lng": 103.1021},
    {"name": "ประจวบคีรีขันธ์", "lat": 11.7987, "lng": 99.8002},
    {"name": "ปทุมธานี", "lat": 14.0450, "lng": 100.5252},
    {"name": "ปราจีนบุรี", "lat": 13.9396, "lng": 101.3607},
    {"name": "ปัตตานี", "lat": 6.8756, "lng": 100.1293},
    {"name": "พะเยา", "lat": 19.1907, "lng": 99.8180},
    {"name": "พังงา", "lat": 8.4384, "lng": 98.5947},
    {"name": "พัทลุง", "lat": 7.6167, "lng": 100.0227},
    {"name": "พิจิตร", "lat": 16.4346, "lng": 100.3652},
    {"name": "พิษณุโลก", "lat": 16.8665, "lng": 100.2642},
    {"name": "เพชรบุรี", "lat": 12.9574, "lng": 99.9546},
    {"name": "เพชรบูรณ์", "lat": 16.4186, "lng": 101.1350},
    {"name": "แม่ฮ่องสอน", "lat": 19.3031, "lng": 97.9819},
    {"name": "ยโสธร", "lat": 15.8007, "lng": 104.2730},
    {"name": "ระนอง", "lat": 9.9316, "lng": 98.6344},
    {"name": "ระยอง", "lat": 12.6802, "lng": 101.2826},
    {"name": "ราชบุรี", "lat": 13.5444, "lng": 99.8142},
    {"name": "ลพบุรี", "lat": 14.8020, "lng": 100.6249},
    {"name": "ลำปาง", "lat": 18.2920, "lng": 99.4806},
    {"name": "ลำพูน", "lat": 18.5657, "lng": 97.4651},
    {"name": "เลย", "lat": 17.4909, "lng": 101.7350},
    {"name": "ศรีสะเกษ", "lat": 15.0970, "lng": 104.3143},
    {"name": "สกลนคร", "lat": 17.1577, "lng": 104.1416},
    {"name": "สงขลา", "lat": 7.1895, "lng": 100.5982},
    {"name": "สตูล", "lat": 7.5856, "lng": 100.0700},
    {"name": "สมุทรปราการ", "lat": 13.6000, "lng": 100.6099},
    {"name": "สมุทรสงคราม", "lat": 13.4135, "lng": 99.9709},
    {"name": "สมุทรสาคร", "lat": 13.5467, "lng": 100.2786},
    {"name": "สระแก้ว", "lat": 13.7906, "lng": 102.0962},
    {"name": "สระบุรี", "lat": 14.5370, "lng": 100.8875},
    {"name": "สิงห์บุรี", "lat": 14.8830, "lng": 100.3950},
    {"name": "สุโขทัย", "lat": 17.0076, "lng": 99.3543},
    {"name": "สุพรรณบุรี", "lat": 14.1228, "lng": 100.1125},
    {"name": "สุราษฎร์ธานี", "lat": 9.1388, "lng": 99.3271},
    {"name": "สุรินทร์", "lat": 14.8882, "lng": 103.4900},
    {"name": "อ่างทอง", "lat": 14.5892, "lng": 100.4539},
    {"name": "อำนาจเจริญ", "lat": 15.7589, "lng": 104.6248},
    {"name": "อุดรธานี", "lat": 17.4137, "lng": 102.7795},
    {"name": "อุตรดิตถ์", "lat": 17.6256, "lng": 100.0903},
    {"name": "อุทัยธานี", "lat": 15.3786, "lng": 99.9889}
]
 
# ข้อมูลเมนูอาหารพร้อมประเภทและราคาพื้นฐาน
food_items = [
    {"food_type": "ไทย", "food_item": "ส้มตำ", "base_price": 50},
    {"food_type": "ไทย", "food_item": "ข้าวเหนียวหมูปิ้ง", "base_price": 80},
    {"food_type": "ไทย", "food_item": "ต้มยำกุ้ง", "base_price": 60},
    {"food_type": "ไทย", "food_item": "แกงเขียวหวาน", "base_price": 100},
    {"food_type": "ไทย", "food_item": "ผัดไทย", "base_price": 70},
    {"food_type": "ญี่ปุ่น", "food_item": "ทาโกยากิ", "base_price": 90},
    {"food_type": "ญี่ปุ่น", "food_item": "โอเด้ง", "base_price": 100},
    {"food_type": "ญี่ปุ่น", "food_item": "ซูชิแซลมอน", "base_price": 150},
    {"food_type": "ญี่ปุ่น", "food_item": "ราเมง", "base_price": 130},
    {"food_type": "ญี่ปุ่น", "food_item": "ข้าวหน้าปลาไหล", "base_price": 180},
    {"food_type": "จีน", "food_item": "เป็ดย่าง", "base_price": 150},
    {"food_type": "จีน", "food_item": "ข้าวมันไก่", "base_price": 90},
    {"food_type": "จีน", "food_item": "บะหมี่เป็ดย่าง", "base_price": 130},
    {"food_type": "จีน", "food_item": "เกี๊ยวน้ำ", "base_price": 80},
    {"food_type": "จีน", "food_item": "หมูหัน", "base_price": 200},
]
 
# ฟังก์ชันคำนวณระยะทาง Haversine (กิโลเมตร)
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # รัศมีโลกเป็นกิโลเมตร
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    return R * c
 
data = []
for province_from in provinces:
    for province_to in provinces:
        if province_from["name"] == province_to["name"]:
            continue  # ไม่เอา province เดียวกัน
        for food in food_items:
            base_price = food["base_price"]
            # ปรับราคา +/- 20%
            adjusted_price = round(base_price * random.uniform(0.8, 1.2), 2)
            distance = round(haversine(province_from["lat"], province_from["lng"], province_to["lat"], province_to["lng"]), 2)
            review_score = round(random.uniform(1, 5), 2)
            data.append({
                "food_type": food["food_type"],
                "food_item": food["food_item"],
                "adjusted_price": adjusted_price,
                "province_from": province_from["name"],
                "province_to": province_to["name"],
                "calculated_distance": distance,
                "review_score": review_score
            })
 
# สร้าง DataFrame และบันทึกเป็น CSV
df = pd.DataFrame(data)
df.to_csv("recommendations.csv", index=False, encoding="utf-8-sig")
 
print("recommendations.csv สร้างเสร็จแล้ว")