# 🍽️ Plate Rental System (Sistema Aluga Piring)

A desktop application built with Python and Tkinter for managing plate rentals. This system allows users to lend out plates from a stock of 20,000, track active borrowings, and process returns with automatic cost calculation.

> **Note:** This project was originally created in **2021** as a Python learning exercise and has been recently pushed to GitHub as part of a deeper exploration of version control and Git workflows.

---

## 📸 Features

### ✅ Plate Lending
- Fill in the borrower's **full name**, **KTP number** (ID card), and **address**
- Specify the **number of plates** to borrow
- Input validation ensures all fields are filled and stock is sufficient
- Stock is automatically decremented upon successful lending

### 🔄 Plate Return
- Select an active borrowing record from the list
- The system automatically calculates:
  - **Rental duration** (in days, minimum 1 day)
  - **Total cost** at a rate of **$0.05 per plate per day**
- Stock is restored upon return

### 📋 Active Borrowing List
- Displays all current borrowings in a scrollable table
- Columns: **ID**, **Name**, **KTP**, **Address**, **Total Plates**, **Borrow Date**

### 📊 Real-Time Stock Display
- A header bar always shows the current available stock

---

## 🛠️ Tech Stack

| Component     | Technology          |
|---------------|---------------------|
| Language      | Python 3            |
| GUI Framework | Tkinter (built-in)  |
| Date Handling | `datetime` module   |

---

## 📦 Prerequisites

- **Python 3.6+** installed on your system
- Tkinter (included by default with most Python installations)

To verify Python and Tkinter are installed:

```bash
python3 --version
python3 -m tkinter
```

> On some Linux distributions, you may need to install Tkinter separately:
> ```bash
> sudo apt-get install python3-tk
> ```

---

## 🚀 How to Run

1. **Clone the repository:**

   ```bash
   git clone https://github.com/JabesNelma/Latihan-1-python.git
   cd Latihan-1-python
   ```

2. **Run the application:**

   ```bash
   python3 rental_bikan.py
   ```

3. The GUI window will open — start lending and returning plates!

---

## 📖 Usage Guide

### Lending Plates

1. Fill in all the fields in the **Borrowing Form** (left panel):
   - **Naran Kompletu** — Borrower's full name
   - **Numeru KTP** — ID card number
   - **Helar** — Address
   - **Total Piring** — Number of plates to borrow
2. Click the **✅ EMPRESTA** button
3. The borrowing record will appear in the **Active Borrowing List**

### Returning Plates

1. Select a record from the **Active Borrowing List** (right panel)
2. Click the **🔄 FALI HILI** button at the bottom
3. A summary dialog will display:
   - Borrower details
   - Rental duration
   - Total cost ($0.05 × plates × days)
4. Stock is automatically updated

---

## 💰 Pricing

| Item                  | Rate                  |
|-----------------------|-----------------------|
| Rental cost per plate | $0.05 / plate / day   |
| Minimum rental period | 1 day                 |
| Initial stock         | 20,000 plates         |

---

## 📁 Project Structure

```
Latihan-1-python/
├── rental_bikan.py    # Main application file (GUI + logic)
└── README.md          # Project documentation
```

---

## 🧠 What I Learned

This project was a hands-on exercise to practice:

- **Python GUI development** using Tkinter
- **Widgets**: `Entry`, `Label`, `Button`, `Treeview`, `LabelFrame`, `Scrollbar`
- **Event handling** and form validation
- **Data management** using Python lists and dictionaries
- **Date arithmetic** with the `datetime` module
- **Layout management** using `pack()` and `grid()`

---

## 📌 Limitations & Future Improvements

- [ ] Data is stored **in memory only** — all records are lost when the app closes
- [ ] Add **persistent storage** (SQLite or file-based)
- [ ] Add **search/filter** functionality for borrowing records
- [ ] Add **export to CSV/PDF** for reporting
- [ ] Add **edit borrower** details feature
- [ ] Implement **user authentication** for operators

---

## 📄 License

This project is open source and available for educational purposes.

---

## 📬 Contact

| Info       | Detail                                                        |
|------------|---------------------------------------------------------------|
| Author     | **Jabes Nelma**                                               |
| GitHub     | [@JabesNelma](https://github.com/JabesNelma)                 |
| Repository | [Latihan-1-python](https://github.com/JabesNelma/Latihan-1-python) |

---

<p align="center">
  Made with ❤️ in 2021 · Pushed to GitHub in 2026
</p>
