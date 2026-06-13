from models.student import Student
from models.company import Company
from models.drive import Drive
from models.offer import Offer
from tkinter import *
from tkinter import simpledialog, messagebox

students = []
companies = []
drives = []
offers = []
root = Tk()
root.withdraw()
while True:
    Menu="""\n===== CAMPUS PLACEMENT MENU =====")
    ("1. Add Student")
    ("2. Add Company")
    ("3. Check Eligibility")
    ("4. Display Students")
    ("5. Add Placement Drive")
    ("6. View Drives")
    ("7. Give Job Offer")
    ("8. View Job Offers")
    ("9. Placement Statistics")
    ("10. Exit")
"""
    A = simpledialog.askinteger("Enter choice: ",Menu)

    if A == 1:
        sid = simpledialog.askstring("student","Student ID: ")
        name = simpledialog.askstring("student","Name: ")
        cgpa = simpledialog.askfloat("student","CGPA: ")
        students.append(Student(sid, name, cgpa))
        messagebox.showinfo("Success","Student added successfully!")

    elif A == 2:
        cname = simpledialog.askstring("company","Company Name: ")
        mcgpa = simpledialog.askfloat("Company","Minimum CGPA: ")
        companies.append(Company(cname, mcgpa))
        messagebox.showinfo("Success","Company added successfully!")

    elif A == 3:
        if not companies:
            messagebox.showinfo("Info","No companies available.")
            continue

        for c in companies:
            messagebox.showinfo(f"\nEligible students for {c.name}")
            found = False
            for s in students:
                if s.cgpa >= c.mincgpa:
                    messagebox.showinfo("-", s.name)
                    found = True
            if not found:
                messagebox.showinfo("success","No eligible students")

    elif A == 4:
        messagebox.showinfo("\n--- Student List ---")
        if not students:
            messagebox.showinfo("No students available.")
        else:
            result=""
            for s in students:
               result += f"{s.sid}   {s.name}   {s.cgpa}\n"

            messagebox.showinfo("Student List", result)


    elif A == 5:
        cname = simpledialog.askstring("Drive","Company Name: ")
        date = simpledialog.askstring("Drive","Drive Date: ")
        drives.append(Drive(cname, date))
        messagebox.showinfo("Success","Drive added successfully!")

    elif A == 6:
        messagebox.showinfo("\n--- Placement Drives ---")
        if not drives:
            messagebox.showinfo("Drives","No drives scheduled.")
        else:
            result=""
            for d in drives:
                result+=f"{d.companyname} on  { d.date}\n"
            messagebox.showinfo("Placement Drives", result)
    elif A == 7:
        sname = simpledialog.askstring("Offer","Student Name: ")
        cname = simpledialog.askstring("Offer","Company Name: ")
        offers.append(Offer(sname, cname))
        messagebox.showinfo("Success","Offer recorded!")

    elif A == 8:
        messagebox.showinfo("Offers","\n--- Job Offers ---")
        if not offers:
            messagebox.showinfo("No offers recorded.")
        else:
            result = ""
            for o in offers:
                  result += (
                    f"{o.studentname} got offer from "
                    f"{o.companyname}\n"
                )

            messagebox.showinfo("Job Offers", result)

    elif A == 9:
        result= (
          f"\n--- Statistics ---"
          f"Total Students:, {len(students)}\n"
          f"Total Companies:, {len(companies)}\n"
          f"Total Drives:, {len(drives)}\n"
          f"Total Offers:, {len(offers)}"
        )
        messagebox.showinfo("Placement Statistics", result)
    elif A == 10:
        messagebox.showinfo("Exit","Exiting system... Goodbye!")
        break

    else:
        messagebox.showinfo("Invalid choice! Try again.")
root.destroy()