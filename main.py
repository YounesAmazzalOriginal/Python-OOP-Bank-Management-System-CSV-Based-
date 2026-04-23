from BankAccount import BankAccount



# # account1 = BankAccount("Anas", "anas@gmail.com", 1500.5, "1234")
# # print(account1.history)
# # print(account1.password)
# # account1.deposit(100.5)
# # account1.get_balance()
# # account1.withdraw(300)
# # account1.get_balance()
# # account1.display_info()
# # print(account1.check_password())
# # account1.change_password("1014")
# # print(account1.check_password())

# # account1.deposit(1000.5)
# # account1.deposit(4000)
# # account1.withdraw(350)
# # account1.withdraw(1050)
# # account1.show_history()

# # # account1.transfer()


# # account2 = BankAccount("younes", "younes@gmail.com", 100, "0600")
# # account2.get_balance()
# # print(account2.id)


# a2 = BankAccount("Omar", "omar.dev@gmail.com", 320, "5678")
# a3 = BankAccount("Yassir", "yassir99@gmail.com", 50, "4321")
# a4 = BankAccount("Sara", "sara.bnk@gmail.com", 900, "1111")
# a5 = BankAccount("Nora", "nora.work@gmail.com", 700, "2222")
# a6 = BankAccount("Hamzafazfza", "hamza.pro@gmail.com", 120, "3333")

a1 = BankAccount("ali", "ali1@gmail.com", 50, "1234")
a2 = BankAccount("omar", "omar2@gmail.com", 120, "2345")
a3 = BankAccount("yassine", "yassine3@gmail.com", 15, "3456")
a4 = BankAccount("nora", "nora4@gmail.com", 800, "4567")
a5 = BankAccount("sara", "sara5@gmail.com", 3000, "5678")
a6 = BankAccount("hamza", "hamza6@gmail.com", 75, "6789")
a7 = BankAccount("mehdi", "mehdi7@gmail.com", 500, "1111")
a8 = BankAccount("amina", "amina8@gmail.com", 25, "2222")
a9 = BankAccount("khalid", "khalid9@gmail.com", 10000, "3333")
a10 = BankAccount("ilyas", "ilyas10@gmail.com", 600, "4444")

a11 = BankAccount("fatima", "fatima11@gmail.com", 90, "5555")
a12 = BankAccount("younes", "younes12@gmail.com", 200, "6666")
a13 = BankAccount("rachid", "rachid13@gmail.com", 5, "7777")
a14 = BankAccount("sami", "sami14@gmail.com", 1500, "8888")
a15 = BankAccount("meryem", "meryem15@gmail.com", 40, "9999")
a16 = BankAccount("taha", "taha16@gmail.com", 7000, "1010")
a17 = BankAccount("zakaria", "zakaria17@gmail.com", 10, "1212")
a18 = BankAccount("lina", "lina18@gmail.com", 950, "1313")
a19 = BankAccount("ahmed", "ahmed19@gmail.com", 80, "1414")
a20 = BankAccount("salma", "salma20@gmail.com", 400, "1515")
a21 = BankAccount("reda", "reda21@gmail.com", 1200, "1616")
a22 = BankAccount("hajar", "hajar22@gmail.com", 35, "1717")
a23 = BankAccount("imad", "imad23@gmail.com", 250, "1818")
a24 = BankAccount("aya", "aya24@gmail.com", 6000, "1919")
a25 = BankAccount("nabil", "nabil25@gmail.com", 22, "2020")
a26 = BankAccount("kawtar", "kawtar26@gmail.com", 300, "2121")
a27 = BankAccount("bilal", "bilal27@gmail.com", 9000, "2223")
a28 = BankAccount("mohamed", "mohamed28@gmail.com", 60, "2323")
a29 = BankAccount("asmaa", "asmaa29@gmail.com", 1100, "2424")
a30 = BankAccount("oumaima", "oumaima30@gmail.com", 18, "2525")
a31 = BankAccount("youness", "youness31@gmail.com", 500, "2626")
a32 = BankAccount("samir", "samir32@gmail.com", 700, "2727")
a33 = BankAccount("hanane", "hanane33@gmail.com", 45, "2828")
a34 = BankAccount("walid", "walid34@gmail.com", 3500, "2929")
a35 = BankAccount("siham", "siham35@gmail.com", 12, "3030")
a36 = BankAccount("tarik", "tarik36@gmail.com", 800, "3131")
a37 = BankAccount("ikram", "ikram37@gmail.com", 5000, "3232")
a38 = BankAccount("adnan", "adnan38@gmail.com", 90, "3334")
a39 = BankAccount("fouad", "fouad39@gmail.com", 20000, "3434")
a40 = BankAccount("saida", "saida40@gmail.com", 33, "3535")
a41 = BankAccount("brahim", "brahim41@gmail.com", 1400, "3636")
a42 = BankAccount("zineb", "zineb42@gmail.com", 27, "3737")
a43 = BankAccount("reda2", "reda43@gmail.com", 600, "3838")
a44 = BankAccount("mouna", "mouna44@gmail.com", 4500, "3939")
a45 = BankAccount("said", "said45@gmail.com", 9, "4040")
a46 = BankAccount("nassim", "nassim46@gmail.com", 100, "4141")
a47 = BankAccount("douae", "douae47@gmail.com", 2500, "4242")
a48 = BankAccount("amine", "amine48@gmail.com", 70, "4343")
a49 = BankAccount("hicham", "hicham49@gmail.com", 8000, "4445")
a50 = BankAccount("malak", "malak50@gmail.com", 55, "4545")



print("\n========== SAFE FUNCTION TEST START ==========\n")

# 💰 DEPOSITS (safe values)
a1.deposit(20)
a2.deposit(50)
a3.deposit(11)
a4.deposit(100)
a5.deposit(200)

# 💸 WITHDRAWALS (safe values only)
a6.withdraw(20)
a7.withdraw(100)
a8.withdraw(10)
a9.withdraw(500)
a10.withdraw(50)

# 📊 BALANCE CHECKS
a11.get_balance()
a12.get_balance()
a13.get_balance()
a14.get_balance()
a15.get_balance()

# 🔐 PASSWORD OPERATIONS (safe)
print(a16.check_password())
a16.change_password(9999)

print(a17.check_password())
a17.change_password(8888)

# 📜 HISTORY TESTS
a18.deposit(30)
a18.withdraw(10)
a18.show_history()

a19.deposit(40)
a19.withdraw(20)
a19.show_history()

# 📊 DISPLAY INFO TESTS
a20.display_info()
a21.display_info()
a22.display_info()

# 💰 MORE MIXED OPERATIONS
a23.deposit(25)
a24.withdraw(1000)
a25.deposit(15)
a26.withdraw(50)
a27.deposit(300)

# 📜 FINAL HISTORY CHECK
a23.show_history()
a24.show_history()
a27.show_history()

print("\n========== SAFE FUNCTION TEST END ==========\n")