import mysql.connector as p

# -------------------------------------------------
# 1. CONNECT TO MYSQL WITHOUT DATABASE (to create one)
# -------------------------------------------------

con=p.connect(host="localhost",user="root",password="admin")
cur=con.cursor()

# -------------------------------------------------
# 2. CREATE DATABASE IF NOT EXISTS
# -------------------------------------------------

cur.execute("CREATE DATABASE IF NOT EXISTS abcd")
con.commit()
cur.close()
con.close()

# -------------------------------------------------
# 3. CONNECT TO THE NEW DATABASE
# -------------------------------------------------

con=p.connect(host="localhost",user="root",password="admin",database="abcd")
cur=con.cursor()

# -------------------------------------------------
# 4. CREATE TABLES IF NOT EXISTS
# -------------------------------------------------

park="CREATE TABLE IF NOT EXISTS park (pid INT PRIMARY KEY AUTO_INCREMENT,pnm VARCHAR(50),level VARCHAR(10),vehicleno VARCHAR(20) UNIQUE,nod INT)"
vehicle="CREATE TABLE IF NOT EXISTS vehicle (vid VARCHAR(20) PRIMARY KEY,vnm VARCHAR(50),dateofpur DATE)"
cur.execute(park)
cur.execute(vehicle)
con.commit()

# -------------------------------------------------
def Add_Record():
    try:
        a=input("Enter the Parking Name: ")
        b=input("Enter level of parking : ")
        c=input("Enter the Vehicle Number : ")
        d=int(input("Enter total number of days for parking: "))
        q="INSERT INTO park (pnm, level, vehicleno, nod) VALUES (%s, %s, %s, %s)"
        cur.execute(q,(a,b,c,d))
        con.commit()
        z="SELECT pid FROM park WHERE vehicleno=%s"
        cur.execute(z,(c,))
        r=cur.fetchone()
        if r:
            print("Parking record added!")
            print(" {} is your parking id".format(r[0]))
        else:
            print("Error retrieving parking ID")
    except p.Error as err:
        print("Database Error:",err)
        con.rollback()
    except ValueError:
        print("Invalid input! Please enter valid data")

# -------------------------------------------------
def RecView():
    try:
        print("Select the search criteria:")
        print("1. Parking ID")
        print("2. Parking Name")
        print("3. Level No")
        print("4. View all records")
        ch=int(input("Enter the choice: "))
        if ch==1:
            s=int(input("Enter Parking id: "))
            sql="SELECT * FROM park WHERE pid=%s"
            cur.execute(sql,(s,))
        elif ch==2:
            s=input("Enter Parking Name: ")
            sql="SELECT * FROM park WHERE pnm=%s"
            cur.execute(sql,(s,))
        elif ch==3:
            s=input("Enter Level: ")
            sql="SELECT * FROM park WHERE level=%s"
            cur.execute(sql,(s,))
        elif ch==4:
            sql="SELECT * FROM park"
            cur.execute(sql)
        else:
            print("Invalid choice")
            return
        d=cur.fetchall()
        if d:
            print("\n(Parking Id, Parking Name, Level, Vehicle No, No. of Days)")
            for i in d:
                print(i)
        else:
            print("No records found")
    except ValueError:
        print("Invalid input! Please enter a number")
    except p.Error as err:
        print("Database Error:",err)

# -------------------------------------------------
def Vehicle_Detail():
    try:
        vid=input("Enter Vehicle No : ")
        vnm=input("Enter Vehicle Name/Model : ")
        dop=input("Enter Date of purchase in (YYYY-MM-DD): ")
        sql="INSERT INTO vehicle (vid, vnm, dateofpur) VALUES(%s,%s,%s)"
        cur.execute(sql,(vid,vnm,dop))
        con.commit()
        print("Vehicle record added!")
    except p.Error as err:
        if "PRIMARY" in str(err):
            print("Vehicle number already exists!")
        else:
            print("Database Error:",err)
        con.rollback()

# -------------------------------------------------
def Vehicle_View():
    try:
        vid=input("Enter the vehicle number : ")
        sql="SELECT park.pid, park.pnm, park.level, vehicle.vid, vehicle.vnm, vehicle.dateofpur FROM park, vehicle WHERE park.vehicleno=vehicle.vid AND vehicle.vid=%s"
        cur.execute(sql,(vid,))
        d=cur.fetchall()
        if d:
            print("\n(Parking Id, Parking Name, Level, Vehicle No, Vehicle Name, Date of purchase)")
            for i in d:
                print(i)
        else:
            print("No records found for this vehicle number")
    except p.Error as err:
        print("Database Error:",err)

# -------------------------------------------------
def remove_p():
    try:
        pid=int(input("Enter the parking id to delete : "))
        sql="DELETE FROM park WHERE pid=%s"
        cur.execute(sql,(pid,))
        con.commit()
        if cur.rowcount > 0:
            print("Parking record deleted for parking id :", pid)
        else:
            print("Parking id not found")
    except ValueError:
        print("Invalid input! Please enter a valid parking id (number)")
    except p.Error as err:
        print("Database Error:", err)
        con.rollback()

# -------------------------------------------------
def remove_v():
    try:
        vid=input("Enter the vehicle number to delete : ")
        sql="DELETE FROM vehicle WHERE vid=%s"
        cur.execute(sql,(vid,))
        con.commit()
        if cur.rowcount>0:
            print("Vehicle record deleted for vehicle no. :",vid)
        else:
            print("Vehicle number not found")
    except p.Error as err:
        print("Database Error:",err)
        con.rollback()

# -------------------------------------------------
def main():
    while True:
        print("\n-------------PARKING MANAGEMENT SYSTEM--------\n")
        print("a : Add Parking Detail")
        print("b : View Parking Detail")
        print("c : Remove Parking Detail")
        print("d : Add Vehicle Detail")
        print("e : Remove Vehicle Record")
        print("f : View Vehicle Details")
        print("g : Exit Program\n")
        ch = input("Please select an option : ")
        if ch=="a":
            Add_Record()
        elif ch=="b":
            RecView()
        elif ch=="c":
            remove_p()
        elif ch=="d":
            Vehicle_Detail()
        elif ch=="e":
            remove_v()
        elif ch=="f":
            Vehicle_View()
        elif ch=="g":
            print("Exiting program")
            cur.close()
            con.close()
            break
        else:
            print("Invalid choice!")
main()
