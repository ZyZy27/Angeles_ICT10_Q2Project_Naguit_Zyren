import json

from pyscript import document # type: ignore
from js import window # type: ignore

ING = {
    "coffee beans":{
        "name": "Coffee Beans",
        "unit": "g",
        "unit_cost": 0.06
    },
    "dairy milk":{
            "name": "Dairy Milk",
            "unit": "ml",
            "unit_cost": 0.35
    },
    "matcha":{
            "name": "Matcha",
            "unit": "g",
            "unit_cost": 0.15
    },
    "almond milk":{
            "name": "Almond Milk",
            "unit": "ml",
            "unit_cost": 0.20
    },
    "sub breve":{
            "name": "Sub Breve",
            "unit": "g",
            "unit_cost": 0.30
     },
    "vanilla syrup":{
                "name": "Vanilla Syrup",
                "unit": "ml",
                "unit_cost": 0.25
    },
    "hazelnut syrup":{
                "name": "Hazelnut Syrup",
                "unit": "ml",
                "unit_cost": 0.30
    },
    "chocolate chips":{
                "name": "Chocolate Chips",
                "unit": "g",
                "unit_cost": 0.10
    }
}

 #===========================
ADMIN_ID = "Krukru90"
SESSION_KEY = "ADMIN_LOGGED_IN"
STG_KEY = "zus_prd"

prds = []
ing_rows = []

def login(event):#check admin id and start session
    admin_id = document.getElementById("admin_id").value.strip()
    status = document.getElementById("login_msg")

    if admin_id == ADMIN_ID:
        window.sessionStorage.setItem(SESSION_KEY, "true")
        window.location.href = "product_builder.html"
    else:
        status.innerHTML = "Invalid Admin ID. Please try again."

def logout(event): #to end admin session
    window.sessionStorage.removeItem(SESSION_KEY)
    window.location.href = "index.html"

#menu checker is for the public and product finder n builder is ONLY for admin
#admin session checker is made to protect the stuff thats only for the admin
#it tells us if nakalogin si boy during a tab session kaya if narefresh the person has to login again

#==================following r for retrieving n saving stuff

def load_prd():
    save_d = window.localStorage.getItem(STG_KEY)

    if not save_d:
        return []

    # we gota read data properly from JSON text to Python

    try: #if may saved na data it will be converted to a python list
        loaded_prd = json.loads(str(save_d)) #macoconvert ba ng python?
        if isinstance(loaded_prd, list): #if yes is it a list?
            return loaded_prd
        else:
            return [] #if both r true edi return the saved datas
    except(ValueError, TypeError):
        return [] #if invalid yung data type or cant be converted to python list, it will return an empty one


def save_prd():
    save_d = json.dumps(prds) #valiktad sya dis time; python to json text para mastore sa localstg
    window.localStorage.setItem(STG_KEY, save_d)#o diva; key:stg_key, value:save_d

def gen_sku():
    high_num = 0
    for prd in prds:
        sku = prd.get("sku", "")# key mo is sku den get its val but if none edi ""

        if sku.startswith("PRD-"): #if start with prd ngani 
            try:
                num = int(sku.split("-")[-1])#isplit in half ang string if may PRD-001 edi ["PRD", "001"]
                #o tapos bat may -1? INDEX NGANIII  edi get "001" from the list tapos int("001")
                high_num = max(high_num, num) #which is bigger high or num; para alam ni gurl if ano ang existing sku num
            except(ValueError, IndexError): #syempre may indexerror ksi wat if walang index -1? okaya 1
                continue

    next_num = high_num + 1 #if may PRD-001 net nyan is PRD-002; oh diva naremeber nya ang previous/highest num kaya ano ang susunod??
    return f"PRD-{next_num:03d}" #3digits

def update_sku_display():
    sku_input = document.getElementById("prd_sku")

    if sku_input is not None: #may nahanap kaya si boy? if yes edi GO GOO
        sku_input.value = gen_sku()


#magkape na tayo

def add_ing(event):#may event ksi button sya malulungkot ka ksi if walang mangyayari diva
    ing_key = document.getElementById("ing_slt").value

    quantity_txt = document.getElementById("ing_qty").value
    status = document.getElementById("ing_status")

    if not quantity_txt: #if tinamad ang user maginput ng quantity pagalitan mo
        status.textContent = "Please enter a quantity!"
        return
    try:
        quantity = float(quantity_txt) #conver to decimal
    except ValueError:#if d pwede pagalitan mo ulit
        status.textContent = "Enter a Valid Quantity!"
        return

    #pero if valid check mo ang value

    if quantity <= 0: #o pwede ba 0 yung quantity ? edi bat inad mo pa yang ing diva
        status.textContent = "Quantity mus be greater that ZERO"
        return
    ing = ING[ing_key] #access ing database so kung coffee bean yung na select edi kukunin ni boy yung dict na yorn
    unit_cost = ing["unit_cost"]
    total = quantity * unit_cost

    new_ing={ #gawa ng bagong dict para refreshed tayo n updated about the new ing; this is for the table too
        "key": ing_key, "name": ing["name"], "quantity": quantity, "unit": ing["unit"], "unit_cost": unit_cost, "total": total
    }
    ing_rows.append(new_ing) #BOOM your qualified parang ganurn
    display_ing()
    document.getElementById("ing_qty").value = ""
    status.textContent = "Ingredient added Successfully!"

def remove_ing(index):
    if 0 <= index < len(ing_rows): #atleast 0 ang index but smaller than num of ing
        ing_rows.pop(index) #expel the item at that index
        display_ing()

def handle_remove_ing(event): #d acc button that giv the index
    btn = event.target.closest("button[data-index]")
    if btn is None:
        return
    index = int(btn.getAttribute("data-index"))
    remove_ing(index)

def display_ing():
    table_body = document.getElementById("ing_table_body")

    table_body.innerHTML = ""#clear the content after finding the table body
    #ksi gusto natin ang latest an ing list
    if len(ing_rows) == 0:
        row = document.createElement("tr")
        cell = document.createElement("td")
        cell.textContent = "No Ingredients added yet"
        cell.colSpan = 5

        row.appendChild(cell)# cell go in row
        table_body.appendChild(row)#row go in table

    else:
        for index, ing in enumerate(ing_rows): #loop while getting index
            row = document.createElement("tr")
            values = [ #values of each ing row
                ing["name"], 
                f'{ing["quantity"]:g} {ing["unit"]}',
                f'P{ing["unit_cost"]:.2f}',
                f'P{ing["total"]:.2f}'
            ]

            for val in values:#eyy nested loop out is for row n inner is for cells for each row
                cell = document.createElement("td")
                cell.textContent = val
                row.appendChild(cell)
            action_cell = document.createElement("td")
            remove_btn = document.createElement("button")
            remove_btn.textContent = "Remove"
            remove_btn.className = "remove_btn"
            remove_btn.setAttribute("data-index", str(index)) #each action cell has remove btn in each row

            action_cell.appendChild(remove_btn)
            row.appendChild(action_cell)
            table_body.appendChild(row)#pasapasa lgn sila ng anak ganurn

    calc_total()


def calc_total():
    total_cost = 0
    for ing in ing_rows:
        total_cost += ing["total"] #yung total like quanity ng ing * cost per unit

    document.getElementById("total_cost").textContent = f'P{total_cost:.2f}'
    update_price()

def update_price(event=None): #defolt val is none
    total_cost= sum(ing["total"] for ing in ing_rows) 
    #for each ing in ing rows take the total n add it

    profit_txt = document.getElementById("profit_input").value
    try:
        profit_percent = float(profit_txt or 0)
    except ValueError:
        profit_percent = 0

    if profit_percent < 0:
        profit_percent = 0

    expected_profit = (total_cost * profit_percent / 100)
    selling_price = total_cost + expected_profit

    document.getElementById("pricing_cost").textContent = f"₱{total_cost:.2f}"

    document.getElementById("expected_profit").textContent = f"₱{expected_profit:.2f}"

    document.getElementById("selling_price").textContent = f"₱{selling_price:.2f}"

def add_prd(event):
    name = document.getElementById("prd_nm").value.strip()#prd name
    status = document.getElementById("prd_msg")
    if not name:
        status.textContent = "Please enter a Product Name"
        return
    if len(ing_rows) == 0:
        status.textContent = "Please add at least 1 Ingredient"
        return
    for prd in prds:#check for dups
        if prd.get("name", "").casefold() == name.casefold():
            status.textContent = "This product name is already in use"
            return
    total_cost = sum(ing["total"] for ing in ing_rows)
    profit_txt = document.getElementById("profit_input").value
    
    try:
        profit_percent = float(profit_txt or 0)

    except ValueError:
        status.textContent = "Enter a valid profit percentage"
        return
    
    if profit_percent < 0:
        status.textContent = "Profit percentage can't be negative"
        return
    
    expected_profit = (total_cost * profit_percent/100)
    selling_price = total_cost + expected_profit
    saved_ing = []

    for ing in ing_rows:
        saved_ing.append(ing.copy())# we want a copy of the of dist para independent sya 

    new_prd = {
        "name": name,
        "sku": gen_sku(),
        "ingredients": saved_ing,
        "total_cost": total_cost,
        "profit_percentage": profit_percent,
        "expected_profit": expected_profit,
        "selling_price": selling_price
    }

    prds.append(new_prd)
    save_prd()
    status.textContent = f'Product Created! SKU: {new_prd["sku"]}' #tinamad na me magcomment gets nmn cguro
#reset na
    document.getElementById("prd_nm").value = "" 
    ing_rows.clear()
    display_ing()
    update_sku_display()

#===========search engines na yey

def srch_prd(event=None):
    search_input = document.getElementById("prd_srch")
    search_text = search_input.value.strip().casefold()
    filtered_prd = [] #matching lng 
    for prd in prds:
        name = prd.get("name", "").casefold()
        sku = prd.get("sku", "").casefold()
        if search_text in name or search_text in sku:
            filtered_prd.append(prd)

    #chekc anong page si boy
    finder_page = document.getElementById("finder_rs")
    menu_page = document.getElementById("menu_rs")

    if finder_page is not None:
        display_prd_finder(filtered_prd)
    elif menu_page is not None:
        display_menu_checker(filtered_prd)

def display_prd_finder(filtered_prd):
    container = document.getElementById("finder_rs")
    container.innerHTML = ""
    if not filtered_prd:
        container.textContent = "No Products Found"
        return
    for prd in filtered_prd:
        card = document.createElement("div")
        card.className = "prd_card"

        name = document.createElement("h2")
        name.textContent = prd["name"]

        sku = document.createElement("p")
        sku.className = "prd_sku"
        sku.textContent = "SKU: " + prd["sku"]

        card.appendChild(name)
        card.appendChild(sku)

        details_grid = document.createElement("div")
        details_grid.className = "prd_details"
        detail_values =  [
            ("Selling Price", prd["selling_price"]),
            ("Total Cost", prd["total_cost"]),
            ("Profit Markup", prd["profit_percentage"])
            ]

        for label_text, val in detail_values:
            detail = document.createElement("div")
            label = document.createElement("span")
            label.className = "detail-label"
            label.textContent = label_text
            value_element = document.createElement("span")
            value_element.className = "detail_value"
            if label_text == "Profit Markup":
                value_element.textContent = f'{val:.2f}%'
            else:
                value_element.textContent =  f"P{val:.2f}"

            detail.appendChild(label)
            detail.appendChild(value_element)

            details_grid.appendChild(detail)

        card.appendChild(details_grid)
        ing_details = document.createElement("details")
        summary = document.createElement("summary")
        summary.textContent = "View Ingredients"
        ing_details.appendChild(summary)
        ingredient_list = document.createElement("ul")
        ingredient_list.className = "ing_list"

        for ing in prd.get("ingredients", []):
            item = document.createElement("li")
            item.textContent = (
                f'{ing["name"]} - '
                f'{ing["quantity"]:g} '
                f'{ing["unit"]}')


            ingredient_list.appendChild(item)

        ing_details.appendChild(ingredient_list)

        card.appendChild(ing_details)

        container.appendChild(card)

def display_menu_checker(filtered_prd):
    container = document.getElementById("menu_rs")
    container.innerHTML = ""

    if not filtered_prd:
            container.textContent = "No Products Found"
            return
    for prd in filtered_prd:
        card = document.createElement("div")
        card.className = "menu_prd"
        information = document.createElement("div")
        name = document.createElement("h2")
        name.textContent = prd["name"]

        sku = document.createElement("p")
        sku.className = "prd_sku"
        sku.textContent = "SKU: " + prd["sku"]

        information.appendChild(name)
        information.appendChild(sku)

        price = document.createElement("div")
        price.className = "menu_price"

        price.textContent = (
        f'₱{prd["selling_price"]:.2f}'
        )

        card.appendChild(information)
        card.appendChild(price)

        container.appendChild(card)

def initialize_page():
    global prds
    builder_page = document.getElementById("ing_table_body")
    finder_page = document.getElementById("finder_rs")
    menu_page = document.getElementById("menu_rs")
    login_page = document.getElementById("admin_id")

    if builder_page is not None or finder_page is not None:
        logged_in = window.sessionStorage.getItem(SESSION_KEY)

        if logged_in != "true":
            window.location.href = "admin_login.html"
            return
    prds = load_prd()
    if builder_page is not None:
        display_ing()
        update_sku_display()
        document.getElementById("ing_status").textContent = "Add Ingredients!"
    elif finder_page is not None:
        srch_prd()
    elif menu_page is not None:
        srch_prd()

initialize_page()







        







    