# ArcOne Mobile App Automation

This repository contains **Appium automation scripts** to test two major HR workflows from the ABC Company mobile app:

- **Attendance Report Search**
- **Employee Check-IN & Leave Application**
---
## Automation Tasks
### Task 1: Attendance Report Search
**Objective:** Automate searching attendance reports in the HR module.
#### Automation Flow:
1. Launch the ABC Company mobile app.
2. Navigate to `HR -> My Attendance`.
3. Input **From Date** and **To Date** (gap ≤ 1 month).
4. Filter by **Status: On Leave**.
5. Validate that results appear.
6. Take a screenshot of search results.
7. Close the app.
---
### Task 2: Check-IN & Leave Application
**Objective:** Automate the employee check-in process and leave application submission.

#### Automation Flow:
1. Launch the ABC Company mobile app.
2. Navigate to `HR -> Check-IN` and complete the check-in.
3. Navigate to `HR -> Leave Application`.
4. Fill all required fields and submit.
5. Take a screenshot of confirmation or listing.
6. Close the app.
---
### Prerequisites
- Python 3.8+
- Appium Server (v2.x)
- Android SDK / Emulator or Real Android Device
- Node.js
- Java JDK
- USB Debugging enabled (for physical devices)
---
### Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/ABC-HR-Appium-Automation.git
   cd ABC-HR-Appium-Automation
2. **Install Python dependencies:** pip install -r requirements.txt
3. **Start Appium server:** appium
---
### Running the Tests
1. **Run Attendance Report Search:** pytest tests/test_attendance_report.py
2. **Run Check-IN & Leave Application:** pytest tests/test_hr_checkin.py
---
### Output
**Part 1: Exploratory Manual Testing and Bug Report:**
[Exploratory and Bug Reporting.pdf](https://github.com/user-attachments/files/21653766/Exploratory.and.Bug.Reporting.pdf)

**Part 2: Test Case Writing:**
- PDF: [Test Cases_Md Miraj Uddin.xlsx - Sheet1.pdf](https://github.com/user-attachments/files/21653771/Test.Cases_Md.Miraj.Uddin.xlsx.-.Sheet1.pdf)
- Excel: [Test Cases_Md Miraj Uddin.xlsx](https://github.com/user-attachments/files/21654706/Test.Cases_Md.Miraj.Uddin.xlsx)

**Part 3: Automation Testing Using Appium**
- Automation Task 1  Video:
https://github.com/user-attachments/assets/b9d655e1-93a5-428f-b1b9-257df76ee325
- Automation Task 2  Video:
https://github.com/user-attachments/assets/4bb622a6-846a-4fbf-893a-e99fe503428d

## Contributing
Pull requests are welcome! For major changes, open an issue first to discuss what you would like to change.

## License
MIT License — free for personal and commercial use.



