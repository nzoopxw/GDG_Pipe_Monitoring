import firebase_admin
from firebase_admin import credentials, db
import random
import time
from datetime import datetime

# 🔹 STEP 1: Connect to Firebase
cred = credentials.Certificate("serviceAccountKey.json")  # filename you downloaded

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://smart-pipe-monitoring-default-rtdb.firebaseio.com/"
})

# 🔹 STEP 2: Reference to database
pipes_ref = db.reference("pipes")

# 🔹 STEP 3: Fake sensor data generator
def generate_sensor_data():
    return {
        "ph": round(random.uniform(6.0, 9.5), 2),
        "turbidity": random.randint(1, 15),
        "tds": random.randint(300, 900),
        "pressure": round(random.uniform(1.5, 3.5), 2),
        "flow": round(random.uniform(1.0, 2.5), 2),
        "timestamp": datetime.now().isoformat()
    }

# 🔹 STEP 4: Push data every 5 seconds
while True:
    data = generate_sensor_data()

    pipes_ref.child("IN-002").update({
        "latest": data
    })

    print("Pushed data:", data)
    time.sleep(5)
