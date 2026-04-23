# 🏦 Python OOP Bank Management System

A simple banking system built using Python Object-Oriented Programming and CSV file storage.

---

## 🚀 Features

- Create bank accounts
- Email and password validation
- Deposit money
- Withdraw money
- Balance tracking
- Transaction history
- Persistent data storage using CSV
- Encapsulation with private attributes

---

## 🧠 Concepts Used

- Object-Oriented Programming (OOP)
- File Handling (CSV)
- Encapsulation
- Properties (getters & setters)
- Basic data validation

---

## 📂 Project Structure

- BankAccount class → handles all banking logic
- createFile() → stores user data in CSV
- updateBalance() → updates balance in file
- existInData() → checks if user exists

---

## ⚙️ How it works

1. Create an account
2. Data is saved in `data.csv`
3. Perform deposits/withdrawals
4. Balance is automatically updated in file
5. Transaction history is stored in memory

---

## 📌 Example Usage

```python
a1 = BankAccount("ali", "ali@gmail.com", 100, "1234")

a1.deposit(50)
a1.withdraw(20)
a1.display_info()
