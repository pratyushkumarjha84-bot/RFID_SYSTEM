# RFID-Based Access Control System using ESP32 and Django

## 📌 Project Overview
This project implements a **secure RFID-based access control system** using the **ESP32 microcontroller** and a **Django web backend**. The system authenticates users through RFID tags and maintains real-time access logs via a web dashboard.

It is designed as part of the **Wireless and Mobile Communications Lab (BECE317P)** and demonstrates practical integration of **IoT hardware with a web-based backend**.

---

## 🎯 Objective
To design and implement a **scalable and secure access control system** where:
- Authorized RFID tags are granted access
- Unauthorized access attempts are logged
- Administrators can manage users and view logs through a web interface

---

## 🛠️ Tools & Technologies

### Hardware
- ESP32-WROOM Microcontroller  
- MFRC522 RFID Reader  
- RFID Tags (13.56 MHz)  
- Breadboard, Jumper Wires, Power Supply  

### Software
- **MicroPython** – ESP32 programming  
- **Django** – Backend framework  
- **Django REST Framework** – API communication  
- **SQLite / PostgreSQL** – Database  
- **HTML, CSS, JavaScript, Tailwind CSS** – Frontend  

---

## ⚙️ System Architecture
1. **RFID Tag Scan**  
   - ESP32 reads UID using RC522 module  

2. **ESP32 → Django Server**  
   - UID is sent via HTTP POST request  

3. **Backend Validation**  
   - Django validates UID  
   - Logs access attempt (valid/invalid)  

4. **Response & Feedback**  
   - ESP32 receives access status  
   - LED/Buzzer indicates result  

---

## ✨ Key Features
- RFID-based authentication system  
- Real-time access logging  
- Secure REST API communication  
- Web-based admin dashboard  
- SQLite database for UID & timestamp storage  

---

## 🧠 Implementation Details

### ESP32 (MicroPython)
- Uses `MFRC522` library for RFID scanning  
- Connects to WiFi network  
- Sends UID securely to backend  
- Provides LED/Buzzer feedback for access result  

### Django Backend
**Models**
- `RFIDUser` – Stores authorized RFID UIDs  
- `AccessLog` – Records every access attempt  
- `AdminUser` – Custom admin authentication  

**Security**
- Token-based API authentication  
- RFID-based pre-authentication  
- Rate limiting for API protection  

---

## 🚧 Challenges & Solutions

| Challenge | Solution |
|---------|---------|
| RFID with MicroPython | Used open-source MFRC522 library |
| Secure ESP32 ↔ Django communication | Token authentication |
| Two-factor authentication | Custom Django login flow |
| Real-time updates | AJAX-based live log updates |

---

## 🔮 Future Enhancements
- Camera module integration  
- Email/SMS alerts for unauthorized access  
- Analytics dashboard with charts  
- NFC / mobile-based access  
- Offline ESP32 caching and sync  

---

## 📷 Screenshots
Screenshots of the RFID scanner UI and access logs are included in the project report.

---

## 📚 Course Information
- **Course Code:** BECE317P  
- **Course:** Wireless and Mobile Communications Lab  

---

## 👨‍💻 Contributors
- **Areen Agrawal** (22BEC0921)  
- **Chirag Saraswat** (22BEC0747)  

---

## ✅ Conclusion
This project demonstrates a **real-world IoT access control solution** combining embedded systems and web technologies. It is suitable for applications such as **labs, hostels, offices, and secure facilities**, offering scalability, security, and ease of management.
