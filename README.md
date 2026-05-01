# 🚚 Delivery Delay Analysis – Operations Case Study

## 📌 Overview
This project analyzes delivery performance in a logistics/distribution environment to identify the root cause of delays and recommend actionable improvements.

The goal was to move beyond surface-level metrics and uncover what is *actually driving late deliveries*.

---

## ❓ Business Problem
Why are deliveries getting delayed?

---

## 📊 Dataset
A simulated logistics dataset representing real-world delivery operations, including:

- Order_ID  
- Warehouse (A, B, C)  
- Distance (km)  
- Order Time  
- Dispatch Delay (Hours)  
- Delivery Time (Hours)  
- Delay Status (Delayed / Not Delayed)  

---

## 🔍 Key Analysis Performed
- Delay rate comparison across warehouses  
- Average dispatch delay by warehouse  
- Relationship between distance and delivery time  
- Impact of dispatch delay on delivery performance  

---

## 💡 Key Insights

- **Warehouse A had a significantly higher delay rate (~60%)** compared to others  
- **Dispatch delays were ~2x higher in Warehouse A**, making it the primary bottleneck  
- **Distance showed weak correlation with delivery time**, indicating it is not the main cause of delays  

👉 **Conclusion:**  
Delivery delays are primarily driven by **dispatch inefficiencies at the warehouse level**, not by delivery distance.

---

## 📈 Visualizations

### Delay Rate by Warehouse  
![Delay Rate](visuals/delay_rate_by_warehouse.png)

### Average Dispatch Delay  
![Dispatch Delay](visuals/avg_dispatch_delay_by_warehouse.png)

### Distance vs Delivery Time  
![Distance vs Delivery](visuals/distance_vs_delivery_time.png)

---

## 🧠 Recommendations

- Improve dispatch scheduling and workflow efficiency  
- Optimize staffing during peak operational hours  
- Monitor warehouse-level KPIs more closely  
- Focus on operational improvements before route optimization  

---

## 🛠️ Tools & Technologies
- Python  
- Pandas  
- Matplotlib  
- Excel (for validation)  

---

## 🚀 How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txts