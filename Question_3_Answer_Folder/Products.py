import os
import csv
import datetime

class PIS_4_HouseMart_Group:

    HM_staffinfo = {}
    HouseMart_Products = {}

    def __init__(self,Product_ID:str,Product_name:str,Product_price:float,Product_quantity:int):
        self._Product_ID = Product_ID
        self._Product_name = Product_name
        self._Product_price = Product_price
        self._Product_quantity = Product_quantity

    def register_HouseMartProducts(self):
        PIS_4_HouseMart_Group.HouseMart_Products[self._Product_ID] = {
            "PRODUCT ID" : self._Product_ID,
            "PRODUCT NAME" : self._Product_name,
            "PRODUCT PRICE" : self._Product_price,
            "PRODUCT QUANTITY" : self._Product_quantity,
        }
    
    @classmethod
    def prompt_add_items(cls):
        # HouseMart_Password = "HouseMartsta77"
        
        while True:
            HouseMart_StaffID = input("Please enter your Staff ID: ").strip().upper()
            HouseMart_Username = input("Please enter Staff Username: ").strip().lower()
            HM_Staff = cls.HM_staffinfo.get(HouseMart_StaffID)
            try:
                if HM_Staff and HM_Staff.get("HouseMart Username","").lower()==HouseMart_Username:
                    print("Welcome To HouseMart Inventory")
                    break
            except ValueError:
                print("Invalid Staff ID or Username. Try again.")
                
        print(f"Welcome {HouseMart_StaffID} to HouseMart Inventory System.You may add a new product")
        HouseMart_PID = input("Enter Product ID: ").strip()
        HouseMart_PName = input("Enter Product Name: ").strip()
        HouseMart_PPrice = float(input("Enter Unit Cost of Product: $ ").strip())
        
        while True:
            try:
                HouseMart_PQty = int(input("Enter product quantity: ").strip())
                break
            except ValueError:
                print("Please enter a whole number")

        HouseMart_InvMem = cls(HouseMart_PID,HouseMart_PName,HouseMart_PPrice,HouseMart_PQty)

        HouseMart_InvMem.register_HouseMartProducts()
        now = datetime.datetime.now()
        adj_time = now.strftime("%d/%m/%Y")

        username = HM_Staff.get("HouseMart Username","") 
    
        fullname = HM_Staff.get("HouseMart Staff name","")
       
        print(f"HouseMart staff with ID: {HouseMart_StaffID}, Username: {username} and Fullname: {fullname}" 
              f"logged in at {adj_time} and registered the following items\n"
              f"1.{HouseMart_PID}-{HouseMart_PName}, Price - {HouseMart_PPrice}, Qty - {HouseMart_PQty}")

        return HouseMart_InvMem

    def add_HouseMartProducts_tocsv(self):
        if not PIS_4_HouseMart_Group.HouseMart_Products:
            print("No products to save yet.")
            return
        
        file_path = os.path.dirname(__file__)
        current_folder = os.path.join(file_path, "HouseMart Catalogue")
        os.makedirs(current_folder, exist_ok=True)
        file_path2 = os.path.join(current_folder, "HouseMart_Products.csv")

        column_names = [
            "PRODUCT ID", "PRODUCT NAME", "PRODUCT PRICE", "PRODUCT QUANTITY"
        ]

        with open (file_path2, "w", newline="", encoding= "utf-8") as file:
            registered_items = csv.DictWriter(file, fieldnames= column_names)
            registered_items.writeheader()

            for each_row in PIS_4_HouseMart_Group.HouseMart_Products.values():
                registered_items.writerow(each_row)
    
    def read_HM_staffname(self):
        file_path2 = os.path.dirname(__file__)
        current_folder2 = os.path.join(file_path2,"HouseMart Catalogue", "HM_staffname.csv")
        if not os.path.exists(current_folder2):
            raise FileNotFoundError(f"CSV not found at: {current_folder2}")
        
        with open(current_folder2, 'r', newline='', encoding= 'utf-8') as HM_file:
            HouseMart_Staff = csv.DictReader(HM_file, skipinitialspace=True)

            for each_staff in HouseMart_Staff:
                staff_ID = (each_staff.get("Staff ID") or "").strip().upper()
                staff_name = (each_staff.get("Staff Name") or "").strip().upper()
                staff_username = (each_staff.get("Staff Username") or "").strip().lower()

                if not (staff_ID and staff_name and staff_username):
                    continue

                PIS_4_HouseMart_Group.HM_staffinfo[staff_ID] = {
                    "HouseMart Staff ID":staff_ID,
                    "HouseMart Staff name":staff_name,
                    "HouseMart Username":staff_username,
                }
        return PIS_4_HouseMart_Group.HM_staffinfo



    def remove_HouseMartProduct_byID(self,HM_ID:str,HM_staffID:str,HM_staffusername:str):
        # Remove from in-memory dictionary(HouseMart_Products)
      
        now = datetime.datetime.now()
        adj_time = now.strftime("%d/%m/%Y")
        if HM_ID in PIS_4_HouseMart_Group.HouseMart_Products:
            removed_HM_ID = PIS_4_HouseMart_Group.HouseMart_Products.pop(HM_ID)
            print(f"On {adj_time},Staff with ID:{HM_staffID}-{HM_staffusername} "
                f"removed item ID:{HM_ID}-{removed_HM_ID.get('PRODUCT NAME','Unknown')}")
        
            self.add_HouseMartProducts_tocsv()
        else:
            print(f"Product ID '{HM_ID}' not found.")
    
    @classmethod
    def prompt_remove_HMProduct(cls):
        HouseMart_StaffID = input("Please enter your Staff ID: ").strip().upper()
        HouseMart_Username = input("Please enter Staff Username: ").strip().lower()
        HM_Staff = cls.HM_staffinfo.get(HouseMart_StaffID)
        try:    
            if HM_Staff and HM_Staff.get("HouseMart Username","").lower()==HouseMart_Username:
                print(f"{HM_Staff}-{HouseMart_Username}")
                remove_HM_ID = input("Please enter the product ID you want to remove:").strip()
                confirm = input(f"Are you sure you want to remove '{remove_HM_ID}'? (y/n): ").strip().lower()

            if confirm != "y":
                print("Cancelled.")
                return

        except ValueError:
            print("Invalid Staff ID or Username. Try again.")

        temp_obj = cls("", "", 0.0, 0)
        temp_obj.remove_HouseMartProduct_by_id(remove_HM_ID,HM_Staff,HouseMart_Username)

        def update_HouseMart_Product(self,HM_staffID:str,HM_staffusername:str,HM_ID:str,HM_updated_name = None,HM_updated_price = None,HM_updated_qty = None):
            HM_product = PIS_4_HouseMart_Group.HouseMart_Products.get(HM_ID)

            if not HM_product:
                print(f"Product ID '{HM_ID}' not found.")
                return
            
            before_HM_update = HM_product.copy()

            if HM_updated_name is not None and str(HM_updated_name).strip():
                HM_product["PRODUCT NAME"] = str(HM_updated_name).strip()

            if HM_updated_price is not None:
                try:
                    up_price = float(HM_updated_price)
                    if up_price < 0:
                        raise ValueError
                    HM_product["PRODUCT PRICE"] = up_price
                except ValueError:
                    print("Price must be a non-negative number. Update skipped for price.")


            if HM_updated_qty is not None:
                try:
                    up_qty = int(HM_updated_qty)
                    if up_qty < 0:
                        raise ValueError
                    HM_product["PRODUCT QUANTITY"] = up_qty
                except ValueError:
                    print("Quantity must be a non-negative whole number. Update skipped for quantity.")
            # Persist to CSV
            self.add_HouseMartProducts_tocsv()
            now = datetime.datetime.now()
            adj_time = now.strftime("%d/%m/%Y")
            print(
                f"On {adj_time}, Staff with ID:{HM_staffID}-{HM_staffusername} updated {HM_ID}: "
                f"Name: {before_HM_update.get('PRODUCT NAME')} → {HM_product.get('PRODUCT NAME')}, "
                f"Price: {before_HM_update.get('PRODUCT PRICE')} → {HM_product.get('PRODUCT PRICE')}, "
                f"Qty: {before_HM_update.get('PRODUCT QUANTITY')} → {HM_product.get('PRODUCT QUANTITY')}"
                )

        @classmethod
        def prompt_update_HMProduct(cls):
            HouseMart_StaffID = input("Please enter your Staff ID: ").strip().upper()
            HouseMart_Username = input("Please enter Staff Username: ").strip().lower()
            HM_Staff = cls.HM_staffinfo.get(HouseMart_StaffID)

            try:    
                if HM_Staff and HM_Staff.get("HouseMart Username","").lower()==HouseMart_Username:
                    print(f"{HM_Staff}-{HouseMart_Username}")
                    
                prompt_HM_ID = input("Please enter the product ID you want to update:").strip()
                up_HM_pID = cls.HouseMart_Products.get(prompt_HM_ID)    
                if not up_HM_pID:
                    print(f"Product ID '{prompt_HM_ID}' not found.")
                    return 
                   
                confirm = input(f"Are you sure you want to update '{prompt_HM_ID}'? (y/n): ").strip().lower()
                if confirm != "y":
                    print("Cancelled.")
                    return
                
                print("\nLeave any field blank to keep current value.")
                print(f"Current Name : {up_HM_pID.get('PRODUCT NAME')}")
                print(f"Current Price: {up_HM_pID.get('PRODUCT PRICE')}")
                print(f"Current Qty  : {up_HM_pID.get('PRODUCT QUANTITY')}")

                # Gather new values (blank means 'no change')
                print(f"{HM_Staff}-{HouseMart_Username} please follow the prompt:")
                HM_new_pname = input("Enter Housemart Product New Name (or blank): ").strip()
                HM_new_pprice = input("Enter Housemart Product New Price (or blank): ").strip()
                HM_new_pqty = input("Enter Housemart Product New Quantity (or blank): ").strip()

                # Convert blanks to None so updater skips them
                HM_new_pname  = HM_new_pname  if HM_new_pname  else None
                HM_new_pprice = HM_new_pprice if HM_new_pprice else None
                HM_new_pqty   = HM_new_pqty   if HM_new_pqty   else None
                
                # Use a temp instance to call the instance updater
                temp = cls("", "", 0.0, 0)
                temp.update_HouseMart_Product(HouseMart_StaffID,HouseMart_Username,prompt_HM_ID, HM_new_pname, HM_new_pprice, HM_new_pqty)

            except ValueError:
                print("Invalid Staff ID or Username. Try again.")

        


        


        
       


        

        








    