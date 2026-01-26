-- Example products for demonstration
-- This file seeds the database with realistic German grocery products

-- Dairy products
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4000417025005', 'Weihenstephan Frische Vollmilch', '1 l', 'Weihenstephan', 'dairy,milk,beverages'),
('4000417025104', 'Weihenstephan Frische Fettarme Milch', '1 l', 'Weihenstephan', 'dairy,milk,beverages'),
('4006040055501', 'Bauer Joghurt Natur', '500 g', 'Bauer', 'dairy,yogurt'),
('4000400130006', 'Kerrygold Original Irische Butter', '250 g', 'Kerrygold', 'dairy,butter'),
('4003880005000', 'Exquisa Frischkäse Natur', '200 g', 'Exquisa', 'dairy,cheese');

-- Bread & Bakery
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4311596451234', 'Harry Vollkorn Toast', '500 g', 'Harry', 'bakery,bread'),
('4000405003008', 'Lieken Urkorn Vollkornbrot', '500 g', 'Lieken Urkorn', 'bakery,bread'),
('4311596456789', 'Golden Toast Buttertoast', '500 g', 'Golden Toast', 'bakery,bread');

-- Beverages
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4029764001807', 'Volvic Mineralwasser Naturell', '1.5 l', 'Volvic', 'beverages,water'),
('4066600204503', 'Coca-Cola Classic', '1.5 l', 'Coca-Cola', 'beverages,soda'),
('4001724819806', 'Hohes C Orangensaft', '1 l', 'Hohes C', 'beverages,juice'),
('4001724005001', 'Krombacher Pils', '0.5 l', 'Krombacher', 'beverages,beer');

-- Produce
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4260123456001', 'Bio Äpfel Elstar', '1 kg', 'Bio', 'produce,fruits,organic'),
('4260123456002', 'Bananen', '1 kg', '', 'produce,fruits'),
('4260123456003', 'Tomaten', '500 g', '', 'produce,vegetables'),
('4260123456004', 'Gurken', '1 Stück', '', 'produce,vegetables'),
('4260123456005', 'Kartoffeln', '2 kg', '', 'produce,vegetables');

-- Meat & Fish
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4000400123001', 'Hähnchenbrust Filet', '500 g', '', 'meat,chicken'),
('4000400123002', 'Rinderhackfleisch', '500 g', '', 'meat,beef'),
('4000400123003', 'Lachsfilet', '250 g', '', 'fish,seafood');

-- Snacks
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4000400234001', 'Milka Alpenmilch Schokolade', '100 g', 'Milka', 'snacks,chocolate,sweets'),
('7622210449283', 'Oreo Original Kekse', '176 g', 'Oreo', 'snacks,cookies'),
('4000400345001', 'Funny-frisch Chipsfrisch ungarisch', '175 g', 'Funny-frisch', 'snacks,chips');

-- Pantry
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('8076809513500', 'Barilla Spaghetti No. 5', '500 g', 'Barilla', 'pantry,pasta'),
('4000400456001', 'Uncle Bens Spitzen-Langkorn-Reis', '1 kg', 'Uncle Bens', 'pantry,rice'),
('4000400567001', 'Rama Cremefine zum Kochen', '250 ml', 'Rama', 'pantry,cooking'),
('4000400678001', 'Thomy Delikatess Senf', '200 ml', 'Thomy', 'pantry,condiments');

-- Frozen
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4000400789001', 'Iglo Rahm-Spinat', '450 g', 'Iglo', 'frozen,vegetables'),
('4000400890001', 'Langnese Cremissimo Vanille', '900 ml', 'Langnese', 'frozen,ice cream');

-- Eggs
INSERT INTO product (gtin, product_name, quantity, brands, categories) VALUES
('4000400901001', 'Frische Eier aus Bodenhaltung', '10 Stück', '', 'dairy,eggs');
