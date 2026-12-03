# ==============================================================================
# โครงการ: ระบบรู้จำและจำแนกประเภทอาหารไทยด้วย YOLOv8
# ไฟล์: food_data.py
# คำอธิบาย: ฐานข้อมูลส่วนผสม วัตถุดิบ และสารก่อภูมิแพ้ของอาหารไทย 10 ชนิด
#          แสดงทั้งชื่อภาษาไทย (Thai) และภาษาอังกฤษ (English)
# ==============================================================================

# รายการวัตถุดิบและสารก่อภูมิแพ้หลักที่เปิดให้ผู้ใช้เลือกติ๊ก (Selectable Allergens / Ingredients)
ALLERGEN_CATEGORIES = [
    {
        "group_id": "seafood",
        "group_name_th": "อาหารทะเลและสัตว์น้ำ (Seafood & Shellfish)",
        "group_name_en": "Seafood & Shellfish",
        "allergens": [
            {"key": "shrimp", "name_th": "กุ้ง", "name_en": "Shrimp", "icon": "fa-solid fa-shrimp"},
            {"key": "crab", "name_th": "ปู", "name_en": "Crab", "icon": "fa-solid fa-hand-holding-hand"},
            {"key": "squid", "name_th": "ปลาหมึก / สัตว์ทะเล", "name_en": "Squid & Seafood", "icon": "fa-solid fa-water"},
            {"key": "fish_sauce", "name_th": "น้ำปลา / สารสกัดจากปลา", "name_en": "Fish Sauce / Fish Extract", "icon": "fa-solid fa-fish"},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "icon": "fa-solid fa-bottle-droplet"},
        ]
    },
    {
        "group_id": "dairy_egg",
        "group_name_th": "ไข่และผลิตภัณฑ์นม (Egg & Dairy)",
        "group_name_en": "Egg & Dairy",
        "allergens": [
            {"key": "egg", "name_th": "ไข่ไก่ / ไข่เป็ด", "name_en": "Egg (Chicken/Duck)", "icon": "fa-solid fa-egg"},
            {"key": "egg_tofu", "name_th": "เต้าหู้ไข่ (มีไข่และถั่วเหลือง)", "name_en": "Egg Tofu (Egg & Soy)", "icon": "fa-solid fa-cubes-stacked"},
            {"key": "milk", "name_th": "นมข้นจืด / นมวัว", "name_en": "Evaporated Milk / Cow Milk", "icon": "fa-solid fa-cow"},
            {"key": "coconut_milk", "name_th": "กะทิ (มะพร้าว)", "name_en": "Coconut Milk", "icon": "fa-solid fa-bowl-rice"},
        ]
    },
    {
        "group_id": "soy_nuts_grain",
        "group_name_th": "ถั่ว กลูเตน และธัญพืช (Soy, Nuts & Gluten)",
        "group_name_en": "Soy, Nuts & Gluten",
        "allergens": [
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว / ซอสถั่วเหลือง", "name_en": "Soy Sauce", "icon": "fa-solid fa-bottle-droplet"},
            {"key": "soybean_paste", "name_th": "เต้าเจี้ยว (มีถั่วเหลือง)", "name_en": "Fermented Soybean Paste", "icon": "fa-solid fa-jar"},
            {"key": "peanut", "name_th": "ถั่วลิสง", "name_en": "Peanut", "icon": "fa-solid fa-seedling"},
            {"key": "flour_gluten", "name_th": "แป้งสาลี / กลูเตน", "name_en": "Wheat Flour / Gluten", "icon": "fa-solid fa-wheat-awn"},
        ]
    },
    {
        "group_id": "meats",
        "group_name_th": "เนื้อสัตว์ (Meats)",
        "group_name_en": "Meats",
        "allergens": [
            {"key": "pork", "name_th": "เนื้อหมู / หมูกรอบ / หมูสับ", "name_en": "Pork (Crispy/Minced)", "icon": "fa-solid fa-bacon"},
            {"key": "chicken", "name_th": "เนื้อไก่", "name_en": "Chicken", "icon": "fa-solid fa-drumstick-bite"},
        ]
    },
    {
        "group_id": "herbs_spices",
        "group_name_th": "ผัก สมุนไพร และเครื่องเทศ (Vegetables & Herbs)",
        "group_name_en": "Vegetables, Herbs & Spices",
        "allergens": [
            {"key": "chili", "name_th": "พริกขี้หนู / พริกเผา", "name_en": "Thai Chili / Chili Paste", "icon": "fa-solid fa-pepper-hot"},
            {"key": "garlic", "name_th": "กระเทียม", "name_en": "Garlic", "icon": "fa-solid fa-clove"},
            {"key": "celery", "name_th": "ขึ้นฉ่าย", "name_en": "Chinese Celery", "icon": "fa-solid fa-leaf"},
            {"key": "curry_powder", "name_th": "ผงกะหรี่", "name_en": "Curry Powder", "icon": "fa-solid fa-mortar-pestle"},
        ]
    }
]

# พจนานุกรมรายละเอียดส่วนผสมของอาหารไทยทั้ง 10 เมนู (Food Ingredients & Allergens Database)
FOOD_DETAILS = {
    "PhatKaphrao": {
        "class_id": "PhatKaphrao",
        "name_th": "ผัดกะเพรา",
        "name_en": "Stir-Fried Holy Basil (Phat Kaphrao)",
        "icon": "fa-solid fa-fire-burner",
        "description_th": "อาหารยอดนิยมอันดับ 1 ของไทย ผัดเนื้อสัตว์กับพริก กระเทียม และใบกะเพราหอมกรุ่น รสชาติเผ็ดร้อนกลมกล่อม",
        "description_en": "Thailand's most popular fast dish: stir-fried meat with holy basil, Thai bird's eye chilies, and fragrant garlic.",
        "ingredients": [
            {"key": "pork", "name_th": "เนื้อหมู / หมูกรอบ", "name_en": "Pork / Crispy Pork", "is_allergen": True},
            {"key": "holy_basil", "name_th": "ใบกะเพรา", "name_en": "Holy Basil", "is_allergen": False},
            {"key": "chili", "name_th": "พริกขี้หนู", "name_en": "Thai Bird's Eye Chili", "is_allergen": True},
            {"key": "garlic", "name_th": "กระเทียม", "name_en": "Garlic", "is_allergen": True},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "fish_sauce", "name_th": "น้ำปลา", "name_en": "Fish Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาวและซีอิ๊วดำ", "name_en": "Light & Dark Soy Sauce", "is_allergen": True},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False},
            {"key": "oil", "name_th": "น้ำมันพืช", "name_en": "Vegetable Oil", "is_allergen": False},
            {"key": "egg", "name_th": "ไข่ดาว (เครื่องเคียงยอดนิยม)", "name_en": "Fried Egg (Popular Topping)", "is_allergen": True}
        ]
    },
    "KhaoMooTodGratiem": {
        "class_id": "KhaoMooTodGratiem",
        "name_th": "ข้าวหมูทอดกระเทียม",
        "name_en": "Garlic Fried Pork with Rice (Khao Moo Tod Gratiem)",
        "icon": "fa-solid fa-drumstick-bite",
        "description_th": "เนื้อหมูหมักเครื่องปรุงทอดคลุกเคล้ากับกระเทียมเจียวสีเหลืองทองหอมกรอบ โรยผักชีเคียงข้าวสวย",
        "description_en": "Tender marinated pork fried to perfection with abundant aromatic crispy golden garlic served over steamed rice.",
        "ingredients": [
            {"key": "pork", "name_th": "เนื้อหมูสันนอกหรือสามชั้น", "name_en": "Pork Loin / Belly", "is_allergen": True},
            {"key": "garlic", "name_th": "กระเทียมไทยสับเจียวกรอบ", "name_en": "Crispy Minced Thai Garlic", "is_allergen": True},
            {"key": "pepper", "name_th": "พริกไทยป่น", "name_en": "Ground White Pepper", "is_allergen": False},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาวและซอสปรุงรส", "name_en": "Soy Sauce & Seasoning Sauce", "is_allergen": True},
            {"key": "fish_sauce", "name_th": "น้ำปลา", "name_en": "Fish Sauce", "is_allergen": True},
            {"key": "flour_gluten", "name_th": "แป้งทอดกรอบ (มีแป้งสาลี)", "name_en": "Crispy Batter Flour (Wheat Gluten)", "is_allergen": True},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False},
            {"key": "coriander", "name_th": "ผักชีโรยหน้า", "name_en": "Fresh Coriander", "is_allergen": False},
            {"key": "rice", "name_th": "ข้าวสวยหอมมะลิ", "name_en": "Jasmine Rice", "is_allergen": False}
        ]
    },
    "FriedKale": {
        "class_id": "FriedKale",
        "name_th": "ผัดคะน้า",
        "name_en": "Stir-Fried Chinese Kale (Pad Kana)",
        "icon": "fa-solid fa-seedling",
        "description_th": "ผักคะน้าสดกรอบผัดไฟแดงด้วยซอสหอยนางรม เต้าเจี้ยว กระเทียม และพริก นิยมรับประทานคู่กับหมูกรอบ",
        "description_en": "Crisp Chinese kale quickly wok-tossed with oyster sauce, fermented soybean paste, garlic, and chili.",
        "ingredients": [
            {"key": "kale", "name_th": "ผักคะน้าสด", "name_en": "Fresh Chinese Kale", "is_allergen": False},
            {"key": "pork", "name_th": "หมูกรอบหรือเนื้อหมู", "name_en": "Crispy Pork / Sliced Pork", "is_allergen": True},
            {"key": "garlic", "name_th": "กระเทียม", "name_en": "Garlic", "is_allergen": True},
            {"key": "chili", "name_th": "พริกขี้หนู", "name_en": "Thai Chili", "is_allergen": True},
            {"key": "soybean_paste", "name_th": "เต้าเจี้ยว (มีถั่วเหลือง)", "name_en": "Fermented Soybean Paste (Soy)", "is_allergen": True},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว", "name_en": "Soy Sauce", "is_allergen": True},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False}
        ]
    },
    "PadPakRuamMit": {
        "class_id": "PadPakRuamMit",
        "name_th": "ผัดผักรวมมิตร",
        "name_en": "Stir-Fried Mixed Vegetables (Pad Pak Ruam Mit)",
        "icon": "fa-solid fa-carrot",
        "description_th": "ผัดผักหลากสีสันเพื่อสุขภาพ เช่น กะหล่ำปลี แครอท บรอกโคลี ข้าวโพดอ่อน และเห็ด ผัดน้ำมันหอยกลมกล่อม",
        "description_en": "A colorful, nutrient-packed medley of fresh vegetables (cabbage, carrot, broccoli, baby corn, mushrooms) stir-fried in savory sauce.",
        "ingredients": [
            {"key": "cabbage", "name_th": "กะหล่ำปลี", "name_en": "Green Cabbage", "is_allergen": False},
            {"key": "carrot", "name_th": "แครอท", "name_en": "Carrot", "is_allergen": False},
            {"key": "broccoli", "name_th": "บรอกโคลี", "name_en": "Broccoli", "is_allergen": False},
            {"key": "baby_corn", "name_th": "ข้าวโพดอ่อน", "name_en": "Baby Corn", "is_allergen": False},
            {"key": "mushroom", "name_th": "เห็ดฟางหรือเห็ดหอม", "name_en": "Straw / Shiitake Mushrooms", "is_allergen": False},
            {"key": "garlic", "name_th": "กระเทียม", "name_en": "Garlic", "is_allergen": True},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว", "name_en": "Soy Sauce", "is_allergen": True},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False}
        ]
    },
    "PadYordMala": {
        "class_id": "PadYordMala",
        "name_th": "ผัดยอดมะระ (ฟักแม้ว)",
        "name_en": "Stir-Fried Chayote Leaves (Pad Yord Mala)",
        "icon": "fa-solid fa-leaf",
        "description_th": "ยอดมะระหวานหรือยอดฟักแม้วสดอ่อน ผัดไฟแดงร้อนๆ รสชาติหวานกรอบธรรมชาติ ชูรสด้วยเต้าเจี้ยวและกระเทียม",
        "description_en": "Tender young chayote shoots wok-fried at high heat with garlic, fresh chili, soybean paste, and oyster sauce.",
        "ingredients": [
            {"key": "chayote_leaves", "name_th": "ยอดมะระหวาน (ยอดฟักแม้ว)", "name_en": "Fresh Chayote Shoots", "is_allergen": False},
            {"key": "garlic", "name_th": "กระเทียม", "name_en": "Garlic", "is_allergen": True},
            {"key": "chili", "name_th": "พริกขี้หนู", "name_en": "Thai Chili", "is_allergen": True},
            {"key": "soybean_paste", "name_th": "เต้าเจี้ยว (มีถั่วเหลือง)", "name_en": "Fermented Soybean Paste (Soy)", "is_allergen": True},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว", "name_en": "Soy Sauce", "is_allergen": True},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False}
        ]
    },
    "BooPadPongali": {
        "class_id": "BooPadPongali",
        "name_th": "ปูผัดผงกะหรี่",
        "name_en": "Stir-Fried Crab in Curry Powder (Boo Pad Pongali)",
        "icon": "fa-solid fa-utensils",
        "description_th": "เนื้อปูผัดกับไข่ไก่ นมข้นจืด น้ำพริกเผา และผงกะหรี่เข้มข้น รสชาตินุ่มนวล หอมมันละมุนลิ้น",
        "description_en": "Succulent crab meat wok-tossed with egg, evaporated milk, mild chili paste, and yellow curry powder creating a creamy savory texture.",
        "ingredients": [
            {"key": "crab", "name_th": "เนื้อปู / ก้ามปู (สัตว์น้ำมีเปลือก)", "name_en": "Crab Meat (Crustacean)", "is_allergen": True},
            {"key": "egg", "name_th": "ไข่ไก่", "name_en": "Egg", "is_allergen": True},
            {"key": "milk", "name_th": "นมข้นจืด (มีนมวัว)", "name_en": "Evaporated Milk (Dairy)", "is_allergen": True},
            {"key": "curry_powder", "name_th": "ผงกะหรี่", "name_en": "Curry Powder", "is_allergen": True},
            {"key": "chili", "name_th": "น้ำพริกเผา (มักมีกุ้งแห้ง/ปลา)", "name_en": "Thai Chili Paste (Shrimp/Fish)", "is_allergen": True},
            {"key": "oyster_sauce", "name_th": "ซอสหอยนางรม", "name_en": "Oyster Sauce", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว", "name_en": "Soy Sauce", "is_allergen": True},
            {"key": "celery", "name_th": "ขึ้นฉ่าย", "name_en": "Chinese Celery", "is_allergen": True},
            {"key": "onion", "name_th": "หอมหัวใหญ่", "name_en": "Onion", "is_allergen": False},
            {"key": "spring_onion", "name_th": "ต้นหอม", "name_en": "Spring Onion", "is_allergen": False}
        ]
    },
    "TomYumGoong": {
        "class_id": "TomYumGoong",
        "name_th": "ต้มยำกุ้ง",
        "name_en": "Tom Yum Goong (Spicy & Sour Prawn Soup)",
        "icon": "fa-solid fa-bowl-food",
        "description_th": "ซุปสมุนไพรไทยระดับตำนาน รสชาติจี๊ดจ๊าดจัดจ้าน ครบรส เปรี้ยว เผ็ด เค็ม หอมข่า ตะไคร้ ใบมะกรูด และกุ้งสด",
        "description_en": "Iconic Thai hot and sour soup infused with lemongrass, galangal, kaffir lime leaves, fresh lime juice, and plump river prawns.",
        "ingredients": [
            {"key": "shrimp", "name_th": "กุ้งแม่น้ำหรือกุ้งสด", "name_en": "Fresh Prawns / Shrimp (Crustacean)", "is_allergen": True},
            {"key": "mushroom", "name_th": "เห็ดฟางหรือเห็ดนางฟ้า", "name_en": "Straw / Oyster Mushrooms", "is_allergen": False},
            {"key": "lemongrass", "name_th": "ตะไคร้", "name_en": "Lemongrass", "is_allergen": False},
            {"key": "galangal", "name_th": "ข่า", "name_en": "Galangal", "is_allergen": False},
            {"key": "kaffir_lime", "name_th": "ใบมะกรูด", "name_en": "Kaffir Lime Leaves", "is_allergen": False},
            {"key": "chili", "name_th": "พริกขี้หนูสวนบุบ", "name_en": "Crushed Thai Bird's Eye Chili", "is_allergen": True},
            {"key": "chili", "name_th": "น้ำพริกเผา (มีกุ้งแห้ง/ปลา)", "name_en": "Thai Roasted Chili Paste", "is_allergen": True},
            {"key": "fish_sauce", "name_th": "น้ำปลาแท้", "name_en": "Fish Sauce", "is_allergen": True},
            {"key": "lime", "name_th": "น้ำมะนาวคั้นสด", "name_en": "Fresh Lime Juice", "is_allergen": False},
            {"key": "milk", "name_th": "นมข้นจืดหรือกะทิ (ต้มยำน้ำข้น)", "name_en": "Evaporated Milk / Coconut Milk", "is_allergen": True},
            {"key": "coriander", "name_th": "ผักชีและผักชีฝรั่ง", "name_en": "Fresh Coriander & Culantro", "is_allergen": False}
        ]
    },
    "TomKhaGai": {
        "class_id": "TomKhaGai",
        "name_th": "ต้มข่าไก่",
        "name_en": "Tom Kha Gai (Chicken Coconut Galangal Soup)",
        "icon": "fa-solid fa-mug-hot",
        "description_th": "ซุปกะทิไก่รสชาตินุ่มนวล หอมกรุ่นกลิ่นข่าอ่อนและตะไคร้ รสชาติเปรี้ยวอมเค็ม หวานมันกะทิอย่างลงตัว",
        "description_en": "Silky, fragrant coconut soup with tender chicken slices, galangal, lemongrass, mushrooms, and a burst of lime juice.",
        "ingredients": [
            {"key": "chicken", "name_th": "เนื้อไก่ (อกหรือสะโพก)", "name_en": "Chicken (Breast or Thigh)", "is_allergen": True},
            {"key": "coconut_milk", "name_th": "กะทิสด (หัวกะทิและหางกะทิ)", "name_en": "Fresh Coconut Milk", "is_allergen": True},
            {"key": "galangal", "name_th": "ข่าแก่และข่าอ่อน", "name_en": "Galangal Slices", "is_allergen": False},
            {"key": "lemongrass", "name_th": "ตะไคร้", "name_en": "Lemongrass Stalks", "is_allergen": False},
            {"key": "kaffir_lime", "name_th": "ใบมะกรูด", "name_en": "Kaffir Lime Leaves", "is_allergen": False},
            {"key": "mushroom", "name_th": "เห็ดฟางหรือเห็ดนางฟ้า", "name_en": "Straw / Oyster Mushrooms", "is_allergen": False},
            {"key": "fish_sauce", "name_th": "น้ำปลาแท้", "name_en": "Fish Sauce", "is_allergen": True},
            {"key": "lime", "name_th": "น้ำมะนาวสด", "name_en": "Fresh Lime Juice", "is_allergen": False},
            {"key": "chili", "name_th": "พริกขี้หนูสวน", "name_en": "Thai Chili", "is_allergen": True},
            {"key": "coriander", "name_th": "ผักชีโรยหน้า", "name_en": "Fresh Coriander", "is_allergen": False}
        ]
    },
    "GaengJued": {
        "class_id": "GaengJued",
        "name_th": "แกงจืดเต้าหู้หมูสับ",
        "name_en": "Clear Soup with Egg Tofu & Minced Pork (Gaeng Jued)",
        "icon": "fa-solid fa-bowl-rice",
        "description_th": "แกงจืดซุปใสรสกลมกล่อม ซดคล่องคอ อุดมด้วยหมูสับหมักนุ่ม เต้าหู้ไข่ ผักกาดขาว สาหร่าย และวุ้นเส้น",
        "description_en": "Comforting, soothing clear broth filled with seasoned minced pork meatballs, soft egg tofu, napa cabbage, glass noodles, and seaweed.",
        "ingredients": [
            {"key": "pork", "name_th": "หมูสับหมักปรุงรส", "name_en": "Seasoned Minced Pork", "is_allergen": True},
            {"key": "egg_tofu", "name_th": "เต้าหู้ไข่ (มีไข่และถั่วเหลือง)", "name_en": "Soft Egg Tofu (Egg & Soy)", "is_allergen": True},
            {"key": "cabbage", "name_th": "ผักกาดขาว", "name_en": "Napa Cabbage", "is_allergen": False},
            {"key": "glass_noodles", "name_th": "วุ้นเส้น", "name_en": "Glass Noodles (Mung Bean)", "is_allergen": False},
            {"key": "seaweed", "name_th": "สาหร่ายทะเลแห้ง", "name_en": "Dried Seaweed", "is_allergen": False},
            {"key": "celery", "name_th": "ขึ้นฉ่ายและต้นหอม", "name_en": "Chinese Celery & Spring Onion", "is_allergen": True},
            {"key": "soy_sauce", "name_th": "ซีอิ๊วขาว", "name_en": "Light Soy Sauce", "is_allergen": True},
            {"key": "garlic", "name_th": "กระเทียมเจียว", "name_en": "Fried Crispy Garlic", "is_allergen": True},
            {"key": "pepper", "name_th": "พริกไทยป่น", "name_en": "Ground White Pepper", "is_allergen": False}
        ]
    },
    "YamWoonSen": {
        "class_id": "YamWoonSen",
        "name_th": "ยำวุ้นเส้น",
        "name_en": "Spicy Glass Noodle Salad (Yam Woon Sen)",
        "icon": "fa-solid fa-pepper-hot",
        "description_th": "ยำวุ้นเส้นรสแซ่บจัดจ้าน เปรี้ยวนำ เผ็ด เค็ม หวาน คลุกเคล้ากุ้งสด ปลาหมึก หมูสับ มะเขือเทศ ขึ้นฉ่าย และถั่วลิสงคั่วกรอบ",
        "description_en": "Vibrant and zesty Thai glass noodle salad tossed with fresh shrimp, squid, minced pork, crunchy roasted peanuts, celery, and a spicy lime dressing.",
        "ingredients": [
            {"key": "glass_noodles", "name_th": "วุ้นเส้นลวก", "name_en": "Boiled Glass Noodles", "is_allergen": False},
            {"key": "shrimp", "name_th": "กุ้งสดลวก", "name_en": "Poached Prawns / Shrimp (Crustacean)", "is_allergen": True},
            {"key": "squid", "name_th": "ปลาหมึกสดลวก (สัตว์ทะเล)", "name_en": "Poached Squid (Mollusk/Seafood)", "is_allergen": True},
            {"key": "pork", "name_th": "หมูสับรวนสุก", "name_en": "Cooked Minced Pork", "is_allergen": True},
            {"key": "peanut", "name_th": "ถั่วลิสงคั่วกรอบ", "name_en": "Roasted Peanuts (Peanut)", "is_allergen": True},
            {"key": "celery", "name_th": "ขึ้นฉ่าย", "name_en": "Chinese Celery", "is_allergen": True},
            {"key": "shallot", "name_th": "หอมแดงหรือหอมหัวใหญ่", "name_en": "Shallots / Onion", "is_allergen": False},
            {"key": "tomato", "name_th": "มะเขือเทศสด", "name_en": "Fresh Tomatoes", "is_allergen": False},
            {"key": "chili", "name_th": "พริกขี้หนูซอย", "name_en": "Sliced Thai Chili", "is_allergen": True},
            {"key": "fish_sauce", "name_th": "น้ำปลาแท้", "name_en": "Fish Sauce", "is_allergen": True},
            {"key": "lime", "name_th": "น้ำมะนาวคั้นสด", "name_en": "Fresh Lime Juice", "is_allergen": False},
            {"key": "sugar", "name_th": "น้ำตาลทราย", "name_en": "Sugar", "is_allergen": False}
        ]
    }
}
