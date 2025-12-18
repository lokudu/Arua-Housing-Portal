===========================================================
      ARUA HOUSING PORTAL - SETUP & EXECUTION GUIDE
===========================================================

Project Description:
A full-stack housing portal designed for the West Nile region, 
enabling property owners to list Hostels, Hotels, and 
Apartments with an integrated recommendation system.

-----------------------------------------------------------
1. PREREQUISITES
-----------------------------------------------------------
Ensure the target computer has the following installed:
- Python 3.10 or higher (Download from python.org)
- PyCharm Community Edition (Optional but recommended)

*IMPORTANT*: When installing Python, check the box 
"Add Python to PATH".

-----------------------------------------------------------
2. FOLDER STRUCTURE
-----------------------------------------------------------
Ensure your project directory contains:
- app.py (Backend)
- static/
    - style.css
    - uploads/ (Folder for stored images)
- templates/
    - index.html
    - login.html
    - upload.html

-----------------------------------------------------------
3. INSTALLATION STEPS
-----------------------------------------------------------
1. Open PyCharm and select "Open" -> Browse to this folder.
2. Open the Terminal at the bottom of PyCharm.
3. Install the required frameworks by typing:
   
   pip install flask flask-sqlalchemy

-----------------------------------------------------------
4. RUNNING THE APPLICATION
-----------------------------------------------------------
1. In PyCharm, open the 'app.py' file.
2. Right-click anywhere in the code and select "Run 'app'".
3. Look at the console output for a link (usually http://127.0.0.1:5000).
4. Click the link to open the portal in your web browser.

-----------------------------------------------------------
5. PRESENTATION TIPS (FOR THE DEMO)
-----------------------------------------------------------
- DATABASE: The file 'arua_housing.db' is auto-generated. 
- IMAGES: When you upload a property, the image is saved to 
  static/uploads. 
- RECOMMENDATIONS: Upload two properties of the same "Type" 
  (e.g., two Hostels) to show how the system automatically 
  recommends similar listings on the homepage.
- SEARCH: Use the search bar on the index page to filter 
  listings live during the demo.

-----------------------------------------------------------
SUPPORT
-----------------------------------------------------------
If 'Address already in use' error appears, restart 
PyCharm or change the port in app.py to 5001.
===========================================================