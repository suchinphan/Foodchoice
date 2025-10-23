import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# Path to your CSV file
csv_file = "recommendations.csv"

# Ensure the CSV file exists
if not os.path.exists(csv_file):
    print(f"ไฟล์ {csv_file} ไม่พบ กรุณาตรวจสอบไฟล์ให้ถูกต้อง")
    exit()

# Load the data
df = pd.read_csv(csv_file)

# Check if the required columns are present
required_columns = ["adjusted_price", "calculated_distance", "review_score"]
for col in required_columns:
    if col not in df.columns:
        print(f"คอลัมน์ '{col}' ไม่พบในข้อมูล")
        exit()

# Prepare the features and target variable
X = df[['adjusted_price', 'calculated_distance']]  # Use both features
y = df['review_score']  # Target variable

# Create and train the model
model = LinearRegression()
try:
    model.fit(X, y)
    print("✅ โมเดลถูกฝึกเรียบร้อยแล้ว")
except Exception as e:
    print(f"เกิดข้อผิดพลาดระหว่างการฝึกโมเดล: {e}")
    exit()

# Save the trained model
try:
    joblib.dump(model, "restaurant_recommendation_model.pkl")
    print("✅ โมเดลถูกบันทึกแล้ว: restaurant_recommendation_model.pkl")
except Exception as e:
    print(f"เกิดข้อผิดพลาดระหว่างการบันทึกโมเดล: {e}")
    exit()

# Function to predict review score (for testing)
def predict_review_score(adjusted_price, calculated_distance):
    features = [[adjusted_price, calculated_distance]]  # Pass both features
    pred = model.predict(features)
    return pred[0]

# Test prediction
if __name__ == "__main__":
    test_price = 100
    test_distance = 50
    pred_score = predict_review_score(test_price, test_distance)
    print(f"คะแนนรีวิวที่ทำนาย: {pred_score:.2f}")
