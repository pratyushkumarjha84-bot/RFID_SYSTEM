# RFID-Based Access Control System using ESP32 and Django

## 📌 Project Overview
This project implements a **secure RFID-based access control system** using an **ESP32 microcontroller** and a **Django web backend**.  
Authorized users are granted access through RFID tags, while all access attempts are logged and monitored in real time via a web dashboard.

This project was developed as part of the **Wireless and Mobile Communications Lab (BECE317P)**.

---

## 🎯 Objective
To design and implement a **scalable and secure access control system** that:
- Authenticates users using RFID tags  
- Logs valid and invalid access attempts  
- Provides an admin dashboard for monitoring and management  

---

## 🛠️ Tools & Technologies

### Hardware
- ESP32-WROOM Microcontroller  
- MFRC522 RFID Reader  
- RFID Tags (13.56 MHz)  
- Breadboard, Jumper Wires  
- Power Supply  

### Software
- **MicroPython** – ESP32 programming  
- **Django** – Backend framework  
- **Django REST Framework** – API communication  
- **SQLite / PostgreSQL** – Database  
- **HTML, CSS, JavaScript, Tailwind CSS** – Frontend UI  

---

## ⚙️ System Architecture
1. RFID tag is scanned using the RC522 reader  
2. ESP32 reads the UID and sends it to the Django backend via REST API  
3. Backend validates the UID and logs the access attempt  
4. Access status is returned to ESP32  
5. LED/Buzzer provides feedback (Access Granted / Denied)  

---

## ✨ Key Features
- RFID-based authentication  
- Real-time access logging  
- Secure REST API communication  
- Admin dashboard for user and log management  
- SQLite database to store UID and timestamps  

---

## 🧠 Implementation Details

### ESP32 (MicroPython)
- Interfaces with RC522 using MFRC522 library  
- Connects to WiFi and sends UID via HTTP POST  
- Receives access status from backend  
- Uses LED/Buzzer for feedback  

### Django Backend
**Models**
- `RFIDUser` – Stores authorized RFID tag UIDs  
- `AccessLog` – Stores scan attempts with timestamp  
- `AdminUser` – Custom admin authentication  

**Security**
- Token-based authentication for ESP32  
- RFID-based pre-authentication  
- Rate limiting on API endpoints  

---

## 📷 Project Screenshots

### 🔌 Circuit Design (ESP32 + RC522)
![Circuit Design Diagram](Images/Screenshot%202026-01-27%20165023.png)

---

### 🧪 Hardware Implementation
![Hardware Setup](Images/Screenshot%202026-01-27%20165034.png)

---

### 🗄️ Database Access Logs
![RFID Access Logs](Images/Screenshot%202026-01-27%20165110.png)

---

### 🌐 Web Dashboard – RFID Scanner
![RFID Scanner Web UI](Images/Screenshot%202026-01-27%20165118.png)

---

## 🚧 Challenges & Solutions

| Challenge | Solution |
|---------|---------|
| Interfacing RFID with MicroPython | Used open-source MFRC522 library |
| Secure ESP32 ↔ Django communication | Implemented token-based authentication |
| Two-factor authentication | Customized Django login workflow |
| Real-time updates | Used AJAX for live dashboard refresh |

---

## 🔮 Future Enhancements
- Camera module for capturing access attempts  
- Email/SMS alerts for unauthorized access  
- Analytics dashboard with charts and heatmaps  
- NFC / mobile-based authentication  
- Offline UID caching on ESP32 with sync support  

---

## 📚 Course Information
- **Course Name:** Wireless and Mobile Communications Lab  
- **Course Code:** BECE317P  

---

## 👨‍💻 Contributors
- **Areen Agrawal** (22BEC0921)  
- **Chirag Saraswat** (22BEC0747)  

---

## ✅ Conclusion
This project demonstrates a **real-world IoT-based access control system** by integrating embedded hardware with a robust web backend.  
It is suitable for applications such as **offices, labs, hostels, and secure facilities**, offering reliability, scalability, and ease of management.
