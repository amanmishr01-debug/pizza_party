# restaurants.py — Menu data for top Manhattan pizza joints

RESTAURANTS = {
    "claudios": {
        "name": "Claudio Pizzeria",
        "address": "598 10th Ave, New York, NY 10036",
        "phone": "(212) 586-3145",
        "hours": "9:00 AM - 3:00 AM",
        "tagline": "Hell's Kitchen favorite — full Italian menu",
        "menu": """
=== PIZZA (Whole Pies) ===
Regular Cheese Pizza - $19.00
Sicilian Cheese Pizza - $30.00
Grandma Pizza (crispy thin square, marinara, basil oil, parmigiano, mozzarella) - $31.50
Grandma Vodka Pizza (crispy thin square, vodka sauce) - $32.00
Upside Down Sicilian Pizza - $31.00
Burrata Grandma Pizza - $31.00
The Hells Kitchen Diavola Sicilian Pizza (diavola sauce, mozzarella, imported pepperoni) - $36.00
Spicy Rigatoni Vodka Pizza - $35.00
The Trio Pizza (mozzarella, pesto, vodka & marinara) - $32.00
La Claudia Pizza (tomato confit, pesto) - $35.50
The Fig Pizza (fig preserves, prosciutto, arugula, goat cheese, balsamic) - $38.00
Claudio's Special Pizza (choice of 3 toppings) - $27.00
Margherita Pizza - $24.50
White Pizza (mozzarella & ricotta) - $22.50
White Veggie Pizza - $24.50
Spicy Buffalo Chicken Pizza - $24.50
Chicken BBQ Pizza - $24.50
Chicken Bacon & Ranch Pizza - $24.50
Claudio's Meat Lover Pizza (sausage, pepperoni, meatball, ham) - $24.50
Claudio's Veggie Delight Pizza - $24.50
Claudio's Supreme Pizza (sausage, pepperoni, onions, peppers, mushrooms) - $24.50
Caesar Salad Pizza - $24.50
EL Ranchero Pizza - $25.50
Vodka Roni Pizza - $26.50
Chicken Parm Pizza - $25.50

=== CAULIFLOWER CRUST GF PIZZA ===
GF Cheese Pizza - $18.00
GF Specialty Pizzas (any variety) - $24.00 each

=== PIZZA BY THE SLICE ===
Regular Slice - $4.42
Pepperoni Slice - $5.46
Sicilian Slice - $5.20
Grandma Slice - $5.46
Chicken Buffalo Slice - $6.50
Hell's Kitchen Slice - $7.02
La Burrata Slice - $7.54
Spicy Toni Slice - $7.12
The Fig Slice - $8.32

=== APPETIZERS & SIDES ===
Garlic Knots - $4.75
Garlic Bread with Cheese - $6.75
Mozzarella Sticks - $9.50
Buffalo Wings (plain, buffalo or bbq) - $10.75
French Fries - $5.00
Chicken Fingers - $11.75
Chicken Fingers with Fries - $14.75
Calamari Fritti - $15.00
Riceball - $5.00
Knot Parm (chicken parm on garlic knot) - $13.47

=== SALADS ===
Garden Salad - $10.50
Greek Salad - $11.75
Caesar Salad - $11.75
Arugula Salad - $12.75
Caprese Salad - $14.00

=== SPECIALTY ROLLS & CALZONES ===
Meatball Roll - $10.50
Chicken Buffalo Roll - $10.50
Pepperoni Roll - $10.50
Plain Calzone - $10.50
Veggie Stromboli - $10.50
Meat Stromboli - $10.50

=== HEROES ===
Chicken Parmigiana Hero - $14.95
Meatball Parmigiana Hero - $14.95
Grilled Chicken Hero - $14.95
Italian Hero - $14.95

=== WRAPS ===
Caesar Chicken Wrap - $9.75
Buffalo Spicy Wrap - $9.75
Chicken Bacon Ranch Wrap - $9.75

=== PASTA ===
Pasta with Marinara - $14.75
Pasta with Vodka Sauce - $16.50
Pasta Bolognese - $16.75
Spaghetti Alla Carbonara - $16.50
Baked Ziti - $16.50
Homemade Lasagna - $17.50
Lobster Ravioli - $18.50

=== BURGERS (with fries & salad) ===
Claudio's Burger - $14.00
Hell's Kitchen Burger - $15.50
Claudio's Burger Special - $17.00

=== DINNERS (with pasta & salad) ===
Chicken Parmigiana Dinner - $20.95
Eggplant Parmigiana Dinner - $20.95
Chicken Marsala Dinner - $23.95
Shrimp Scampi Dinner - $24.95

=== DESSERTS ===
Cannoli - $6.50
Tiramisu - $6.50
NY Cheesecake - $6.50
Carrot Cake - $6.50
Red Velvet Cake - $6.50
Chocolate Fudge Cake - $6.50

=== DRINKS ===
Soda - $2.30
Poland Spring Water - $1.95
San Pellegrino Fruit - $3.50
San Pellegrino Sparkling Water - $4.00
Snapple - $3.75
Joe Tea - $4.99
"""
    },
    "joes": {
        "name": "Joe's Pizza",
        "address": "7 Carmine St, New York, NY 10014",
        "phone": "(212) 366-1182",
        "hours": "10:00 AM - 4:00 AM",
        "tagline": "Greenwich Village icon since 1975 — classic NY slice",
        "menu": """
=== PIZZA (Whole Pies) ===
Cheese Pizza - $28.00
Cheese Pizza with One Topping - $32.00
Cheese Pizza with Two Toppings - $34.00
Cheese Pizza with Three Toppings - $36.00
Fresh Mozzarella Pizza - $32.00
Fresh Mozzarella with One Topping - $36.00
Fresh Mozzarella with Two Toppings - $38.00
Fresh Mozzarella with Three Toppings - $40.00
Sicilian Square Cheese Pizza - $32.00
Sicilian with One Topping - $36.00
Sicilian with Two Toppings - $38.00
Sicilian with Three Toppings - $40.00
White Cheese Pizza - $32.00
White with One Topping - $36.00
Marinara (cheese-less, vegan) - $26.00
Veggie Pizza (broccoli, mushrooms, peppers, onions, olives) - $35.00
Meat Lover Pizza (meatball, sausage, pepperoni) - $36.00

=== PIZZA BY THE SLICE ===
Cheese Slice - $4.50
Fresh Mozzarella Slice - $5.50
Sicilian Slice - $5.50
White Slice - $5.50
Pepperoni Slice - $5.50

Available toppings: pepperoni, sausage, mushrooms, onions, peppers, olives, broccoli, meatball, anchovies, extra cheese

=== SALADS ===
Joe's House Salad (iceberg, cucumbers, peppers, olives, artichokes, tomatoes, red onions) - $10.00

=== BEVERAGES ===
Soda - $3.50
Imported Soda - $4.50
Stewart's Soda - $3.50
Water - $2.00
Snapple - $3.50
"""
    },
    "prince_street": {
        "name": "Prince Street Pizza",
        "address": "27 Prince St, New York, NY 10012",
        "phone": "(212) 966-4100",
        "hours": "10:00 AM - 5:00 AM",
        "tagline": "Home of the legendary SoHo Square — Sicilian & Neapolitan",
        "menu": """
=== ROUND PIES (Neapolitan Style) ===
The Original Prince (classic tomato sauce, mozzarella) - $26.84
The Fancy Prince (Margherita - fresh mozzarella, basil, EVOO) - $36.40
Buzzy Broome Vodka (vodka sauce, fresh mozzarella, pecorino) - $36.40
Green Machine / Pesto Pie (pesto, mozzarella, ricotta, olives) - $38.40
Smoked Mutz (tomato sauce, smoked mozzarella, basil) - $36.40
Napolitana / Pepperoni Pie (spicy sauce, curly pepperoni, mozzarella) - $31.00
Broadway Breadcrumb (no cheese - marinara, breadcrumbs, pecorino, vegan option) - $36.50
Truffle Mushroom Pie (mushrooms, smoked mozz, whipped ricotta, pesto, pecorino) - $42.00

=== SOHO SQUARE PIES (Sicilian Style) ===
SoHo Square Cheese - $38.50
Mercer Margarita Grandma (garlic, EVOO, fresh mozzarella, basil) - $38.50
Spicy Spring (fra diavolo sauce, spicy pepperoni, fresh mozzarella) - $47.84
Meat Lover Square (sausage + pepperoni) - $53.85
Burger Pie (seasoned ground beef, American cheese, pickles, special sauce) - $48.00

=== SLICES ===
Cheese Slice - $4.50
Pepperoni Slice - $5.50
SoHo Square Slice (pepperoni) - $6.50
Vodka Slice - $5.50
Margherita Slice - $5.50
Grandma Slice - $5.50

=== DESSERTS ===
Italian Rainbow Cake - $8.00
NY Cheesecake - $8.00
Flourless Chocolate Cake - $8.00
Cannoli - $7.00

=== BEVERAGES ===
Soda - $3.00
Water - $2.50
San Pellegrino - $4.00
"""
    },
    "ny_pizza_suprema": {
        "name": "NY Pizza Suprema",
        "address": "413 8th Ave, New York, NY 10001",
        "phone": "(212) 594-8939",
        "hours": "10:30 AM - 12:00 AM",
        "tagline": "Across from MSG — rated #1 slice in Manhattan by Slice Harvester",
        "menu": """
=== SIGNATURE PIZZA PIES ===
NYC Round Cheese Pizza (award-winning thin crust, homemade sauce, pecorino, mozzarella) - $28.00
Fresh Mozzarella Pizza (pomodoro sauce, fresh mozz, pecorino, EVOO) - $34.00
Burrata Pizza (tomato sauce, pecorino, mozzarella, burrata, basil) - $36.00
White Ricotta Pizza (whipped ricotta, pecorino, garlic, EVOO) - $32.00
Grandma Pizza (square, light sauce, mozzarella) - $32.00
Upside Down Pizza (reversed crust and toppings) - $34.00
Suprema Special (sausage, pepperoni, onions, peppers, mushrooms) - $38.00

=== SPECIALTY PIZZA PIES ===
BBQ Chicken Pizza - $36.00
Chicken Cutlet Pizza (breaded chicken, pecorino, mozzarella) - $36.00
Fig & Goat Cheese Pizza (fig spread, bacon, goat cheese, pecorino) - $38.00
Mushroom Ricotta Honey Pizza (ricotta, mushrooms, hot honey) - $36.00
Meat Lovers Pizza (ham, sausage, pepperoni, meatball) - $38.00
Half & Half Specialty (choice of 2 specialties) - $38.00

=== VEGETABLE & VEGAN PIES ===
Vegan Cheese Pizza (vegan mozzarella, tomato, basil) - $30.00
Vegan Truffle Pizza (macadamia alfredo truffle sauce, vegan mozz, spinach) - $34.00
Spinach Dip Pizza (white sauce, spinach, mozzarella) - $34.00
Eggplant Pizza (onion tomato sauce, eggplant, mozzarella) - $34.00

=== SLICES ===
Cheese Slice - $4.50
Fresh Mozzarella Slice - $5.50
Sicilian Slice - $5.50
Pepperoni Slice - $5.50
White Ricotta Slice - $5.50
Grandma Slice - $5.50
Upside Down Slice - $5.50

=== BEVERAGES ===
Soda - $3.00
Water - $2.00
Snapple - $3.50
"""
    },
    "patsys": {
        "name": "Patsy's Pizzeria",
        "address": "2287 1st Ave, New York, NY 10035",
        "phone": "(212) 534-9783",
        "hours": "11:00 AM - 11:00 PM",
        "tagline": "East Harlem legend since 1933 — coal oven, invented the slice",
        "menu": """
=== PIZZA ===
Cheese Pizza (12") - $20.00
Cheese Pizza (16") - $26.00
Fresh Mozzarella Pizza (12") - $24.00
Fresh Mozzarella Pizza (16") - $30.00
Margherita Pizza (fresh mozzarella, basil, San Marzano) (12") - $24.00
Margherita Pizza (16") - $30.00
White Pizza (ricotta, mozzarella, garlic) (12") - $22.00
White Pizza (16") - $28.00
Pepperoni Pizza (12") - $24.00
Pepperoni Pizza (16") - $30.00
Sausage Pizza (12") - $24.00
Sausage Pizza (16") - $30.00
Veggie Pizza (mushrooms, peppers, onions, olives) (12") - $26.00
Veggie Pizza (16") - $32.00

Toppings: pepperoni, sausage, mushrooms, onions, peppers, olives, anchovies, meatball, extra cheese - $3.00 (12") / $4.00 (16") each

=== SLICES ===
Cheese Slice - $4.00
Pepperoni Slice - $5.00
Fresh Mozzarella Slice - $5.50

=== APPETIZERS ===
Garlic Knots (6) - $5.00
Mozzarella Sticks - $9.00
Chicken Wings (buffalo or BBQ) - $12.00
Fried Calamari - $14.00

=== HEROES ===
Chicken Parm Hero - $14.00
Meatball Parm Hero - $13.00
Eggplant Parm Hero - $13.00
Italian Hero - $13.00

=== PASTA ===
Spaghetti Marinara - $14.00
Penne Vodka - $16.00
Baked Ziti - $16.00
Chicken Parmigiana with Pasta - $20.00

=== SALADS ===
Garden Salad - $9.00
Caesar Salad - $11.00
Antipasto Salad - $14.00

=== DESSERTS ===
Cannoli - $6.00
Tiramisu - $7.00
Cheesecake - $7.00

=== BEVERAGES ===
Soda - $2.50
Water - $2.00
Snapple - $3.50
"""
    },
    "rubirosa": {
        "name": "Rubirosa",
        "address": "235 Mulberry St, New York, NY 10012",
        "phone": "(212) 965-0500",
        "hours": "11:30 AM - 11:00 PM",
        "tagline": "Nolita celebrity favorite — thin-crust family recipes from Staten Island",
        "menu": """
=== PIZZA (Whole Pies Only) ===
Classic Cheese Pizza - $24.00
Margherita (fresh mozzarella, tomato, basil) - $26.00
Tie Dye (vodka sauce, marinara, pesto, mozzarella) - $28.00
Pepperoni Pizza - $27.00
Vodka Pizza (vodka sauce, fresh mozzarella) - $28.00
White Pizza (ricotta, mozzarella, garlic) - $26.00
Sausage & Peppers Pizza - $28.00
Honey Pie (mozzarella, sopressata, hot honey) - $30.00
Truffle Pizza (truffle cream, mushrooms, fontina) - $32.00
Garden Pizza (roasted vegetables, fresh mozzarella) - $28.00

=== APPETIZERS ===
Burrata (with roasted tomatoes, basil) - $18.00
Fried Calamari - $16.00
Meatballs (ricotta, basil, tomato sauce) - $16.00
Garlic Bread - $10.00
Caesar Salad - $14.00

=== PASTA ===
Rigatoni Vodka - $22.00
Cacio e Pepe - $20.00
Spaghetti & Meatballs - $24.00
Penne Bolognese - $22.00
Chicken Parmigiana with Pasta - $26.00

=== ENTREES ===
Chicken Parmigiana - $26.00
Eggplant Parmigiana - $22.00
Grilled Salmon - $28.00
Branzino - $32.00

=== DESSERTS ===
Tiramisu - $12.00
Cannoli - $10.00
Panna Cotta - $10.00

=== BEVERAGES ===
Soda - $4.00
San Pellegrino - $6.00
Iced Tea - $4.00
"""
    },
    "upside": {
        "name": "Upside Pizza",
        "address": "598 8th Ave, New York, NY 10018",
        "phone": "(212) 920-5550",
        "hours": "10:00 AM - 2:00 AM",
        "tagline": "Elevated NY slice near Times Square — creative toppings",
        "menu": """
=== PIZZA BY THE SLICE ===
Classic Cheese Slice - $4.50
Pepperoni Slice - $5.50
Upside Down Slice (sauce on top) - $5.50
Vodka Slice - $6.00
Grandma Slice - $6.00
Buffalo Chicken Slice - $6.50
White Slice (ricotta, mozzarella, garlic) - $5.50
Veggie Slice - $6.00
Meat Lovers Slice - $6.50
Special of the Day Slice - $7.00

=== PIZZA (Whole Pies) ===
Classic Cheese Pizza - $24.00
Pepperoni Pizza - $28.00
Margherita Pizza - $28.00
Vodka Pizza - $30.00
White Pizza - $28.00
Veggie Pizza - $30.00
Meat Lovers Pizza - $32.00
Upside Down Pizza - $30.00
Grandma Pizza - $30.00
Build Your Own (cheese + toppings $3 each) - $24.00+

=== SIDES ===
Garlic Knots (6) - $5.00
Mozzarella Sticks - $8.00
Chicken Tenders & Fries - $12.00
French Fries - $5.00
Buffalo Wings (6) - $10.00

=== SALADS ===
Garden Salad - $9.00
Caesar Salad - $10.00
Greek Salad - $11.00

=== BEVERAGES ===
Soda - $2.50
Water - $2.00
Snapple - $3.50
San Pellegrino - $4.00
"""
    },
    "angelos": {
        "name": "Angelo's Coal Oven Pizzeria",
        "address": "117 W 57th St, New York, NY 10019",
        "phone": "(212) 333-4333",
        "hours": "11:00 AM - 10:00 PM",
        "tagline": "Midtown coal-fired pies — crispy charred perfection",
        "menu": """
=== COAL OVEN PIZZA (12-inch personal) ===
Margherita (San Marzano, fresh mozzarella, basil) - $18.00
Marinara (San Marzano, garlic, oregano, no cheese) - $16.00
Classic Cheese - $17.00
Pepperoni - $20.00
Sausage & Peppers - $21.00
White Pizza (ricotta, mozzarella, garlic) - $19.00
Quattro Formaggi (mozzarella, gorgonzola, fontina, parmigiano) - $22.00
Prosciutto & Arugula - $24.00
Veggie (mushrooms, peppers, onions, olives, artichokes) - $21.00

=== COAL OVEN PIZZA (16-inch) ===
Margherita - $26.00
Classic Cheese - $24.00
Pepperoni - $28.00
Sausage & Peppers - $30.00
White Pizza - $28.00
Quattro Formaggi - $32.00
Prosciutto & Arugula - $34.00

=== APPETIZERS ===
Garlic Bread - $8.00
Bruschetta - $12.00
Fried Calamari - $14.00
Meatballs (3) - $12.00
Caprese Salad - $14.00

=== SALADS ===
Caesar Salad - $12.00
Mixed Green Salad - $10.00
Arugula Salad (parmigiano, lemon) - $13.00

=== PASTA ===
Penne Vodka - $18.00
Rigatoni Bolognese - $20.00
Spaghetti & Meatballs - $20.00
Chicken Parm with Pasta - $24.00

=== DESSERTS ===
Cannoli - $8.00
Tiramisu - $10.00
Nutella Pizza - $14.00

=== BEVERAGES ===
Soda - $3.00
San Pellegrino (500ml) - $4.00
San Pellegrino (1L) - $7.00
Water - $2.50
"""
    },
    "keste": {
        "name": "Kesté Pizza e Vino",
        "address": "77 Fulton St, New York, NY 10038",
        "phone": "(212) 939-7500",
        "hours": "11:30 AM - 10:00 PM",
        "tagline": "Authentic Neapolitan — ingredients imported from Italy",
        "menu": """
=== PIZZA ROSSA (Red) ===
Margherita DOC (buffalo mozzarella, San Marzano, basil) - $22.00
Margherita (fior di latte, tomato, basil) - $18.00
Marinara (tomato, garlic, oregano, no cheese) - $16.00
Diavola (spicy salami, tomato, mozzarella) - $21.00
Regina (tomato, mozzarella, mushrooms, ham, olives) - $22.00
Salsiccia (sausage, tomato, mozzarella, peppers) - $21.00
Napoletana (tomato, mozzarella, anchovies, capers, olives) - $21.00
Vegetariana (tomato, mozzarella, mixed grilled vegetables) - $20.00

=== PIZZA BIANCA (White) ===
Quattro Formaggi (mozzarella, gorgonzola, parmigiano, ricotta) - $22.00
Crudo (prosciutto di Parma, arugula, parmigiano, mozzarella) - $24.00
Tartufo (truffle cream, mushrooms, mozzarella) - $26.00
Patate (potato, rosemary, mozzarella, pancetta) - $22.00
Pistachio (pistachio cream, mortadella, burrata, parmigiano) - $26.00

=== ANTIPASTI ===
Bruschetta Pomodoro - $10.00
Burrata (with cherry tomatoes, basil) - $16.00
Arancini (3 rice balls) - $12.00
Prosciutto e Melone - $16.00

=== INSALATA ===
Insalata Mista - $10.00
Caesar Salad - $12.00
Caprese - $14.00

=== DOLCI ===
Tiramisu - $10.00
Panna Cotta - $9.00
Nutella Calzone - $12.00
Cannoli - $8.00

=== BEVANDE ===
Soda - $3.00
San Pellegrino - $5.00
Limonata - $4.00
Water - $2.50
"""
    },
    "famous_bens": {
        "name": "Famous Ben's Pizza",
        "address": "177 Spring St, New York, NY 10012",
        "phone": "(212) 966-4494",
        "hours": "10:00 AM - 3:00 AM",
        "tagline": "SoHo institution since 1979 — featured in Men in Black 2",
        "menu": """
=== PIZZA (Whole Pies) ===
Cheese Pizza - $22.00
Pepperoni Pizza - $26.00
Sausage Pizza - $26.00
Mushroom Pizza - $26.00
Margherita Pizza (fresh mozzarella, basil) - $26.00
White Pizza (ricotta, mozzarella, garlic) - $24.00
Veggie Pizza (mushrooms, peppers, onions, olives, broccoli) - $28.00
Meat Lovers Pizza (pepperoni, sausage, meatball, ham) - $30.00
Palermo Pizza (olive oil, bread crumbs, onion puree — Sicilian specialty) - $28.00
Supreme Pizza (pepperoni, sausage, mushrooms, peppers, onions) - $30.00
Sicilian Cheese Pizza - $26.00
Grandma Pizza - $28.00

Toppings: $3.00 each — pepperoni, sausage, mushrooms, onions, peppers, olives, broccoli, anchovies, extra cheese, meatball, ham, bacon

=== PIZZA BY THE SLICE ===
Cheese Slice - $3.75
Pepperoni Slice - $5.00
Sausage Slice - $5.00
Sicilian Slice - $5.00
Grandma Slice - $5.50
Margherita Slice - $5.50
White Slice - $5.00
Veggie Slice - $5.50
Fresh Mozzarella Slice - $5.50

=== HEROES ===
Chicken Parm Hero - $13.00
Meatball Parm Hero - $12.00
Eggplant Parm Hero - $12.00
Italian Hero - $12.00
Grilled Chicken Hero - $13.00

=== PASTA ===
Spaghetti Marinara - $13.00
Penne Vodka - $15.00
Baked Ziti - $15.00
Chicken Parm with Pasta - $18.00
Eggplant Parm with Pasta - $16.00

=== CALZONES & ROLLS ===
Calzone (ricotta, mozzarella) - $10.00
Pepperoni Roll - $9.00
Sausage Roll - $9.00
Chicken Roll - $10.00

=== SALADS ===
Garden Salad - $8.00
Caesar Salad - $10.00
Greek Salad - $11.00

=== SIDES ===
Garlic Knots (6) - $4.00
French Fries - $5.00
Mozzarella Sticks - $8.00
Chicken Fingers - $10.00
Buffalo Wings - $10.00

=== DESSERTS ===
Cannoli - $5.00
Cheesecake - $5.00

=== BEVERAGES ===
Soda - $2.50
Water - $2.00
Snapple - $3.00
"""
    },
}
