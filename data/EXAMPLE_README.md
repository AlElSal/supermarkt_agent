# Example Database - Quick Demo

This is a ready-to-use example database with 30 realistic German grocery products.

## Quick Start

### 1. Create Example Database (30 products)

```bash
cd data
python3 create_example.py
```

This creates `example_grocery.db` with:
- ✅ 8 Berlin stores
- ✅ 30 realistic products (milk, bread, eggs, butter, etc.)
- ✅ 240 prices (30 products × 8 stores)
- ✅ ~19 promotions (8% of prices)

### 2. Run Example Queries

```bash
python3 example_queries.py
```

This shows:
1. All stores
2. Sample products
3. Cheapest milk across all stores
4. Shopping list comparison (Milk, Bread, Eggs, Butter)
5. Top promotions today
6. Price comparison for butter
7. Database statistics

## Example Output

### Shopping List Comparison

```
Store                          | Chain        | Items | Total  | Promos
--------------------------------------------------------------------------------
LIDL Steglitz                  | LIDL         | 4/4   | €15.21 | 1
LIDL Lichterfelde              | LIDL         | 4/4   | €15.37 | 0
EDEKA Center Steglitz          | EDEKA        | 4/4   | €15.48 | 1
ALDI Nord Zehlendorf           | ALDI_NORD    | 4/4   | €15.62 | 1
```

**Result**: LIDL Steglitz is cheapest for this shopping list!

### Top Promotions

```
🔥 LIDL Lichterfelde Süd          | € 0.59 | Krombacher Pils
🔥 EDEKA Center Steglitz          | € 1.26 | Volvic Mineralwasser
🔥 ALDI Nord Steglitz             | € 1.35 | Krombacher Pils
```

## Products Included

**Dairy (5):**
- Weihenstephan Vollmilch (1L)
- Weihenstephan Fettarme Milch (1L)
- Bauer Joghurt Natur (500g)
- Kerrygold Butter (250g)
- Exquisa Frischkäse (200g)

**Bread & Bakery (3):**
- Harry Vollkorn Toast (500g)
- Lieken Urkorn Vollkornbrot (500g)
- Golden Toast Buttertoast (500g)

**Beverages (4):**
- Volvic Mineralwasser (1.5L)
- Coca-Cola Classic (1.5L)
- Hohes C Orangensaft (1L)
- Krombacher Pils (0.5L)

**Produce (5):**
- Bio Äpfel Elstar (1kg)
- Bananen (1kg)
- Tomaten (500g)
- Gurken (1 Stück)
- Kartoffeln (2kg)

**Meat & Fish (3):**
- Hähnchenbrust Filet (500g)
- Rinderhackfleisch (500g)
- Lachsfilet (250g)

**Snacks (3):**
- Milka Alpenmilch Schokolade (100g)
- Oreo Original Kekse (176g)
- Funny-frisch Chipsfrisch (175g)

**Pantry (4):**
- Barilla Spaghetti (500g)
- Uncle Bens Reis (1kg)
- Rama Cremefine (250ml)
- Thomy Senf (200ml)

**Frozen (2):**
- Iglo Rahm-Spinat (450g)
- Langnese Cremissimo Vanille (900ml)

**Eggs (1):**
- Frische Eier (10 Stück)

## Custom Queries

You can run your own queries:

```bash
sqlite3 example_grocery.db "
SELECT 
  s.store_name,
  p.product_name,
  sp.price_amount
FROM store_price sp
JOIN store s ON s.id = sp.store_id
JOIN product p ON p.id = sp.product_id
WHERE p.product_name LIKE '%Schokolade%'
ORDER BY sp.price_amount ASC;
"
```

## Files

- `create_example.py` - Creates example database
- `example_queries.py` - Runs example queries
- `seed_products.sql` - 30 example products
- `example_grocery.db` - Generated database (after running create_example.py)

## Next Steps

Once you've explored the example:

1. **Scale up**: Use `cli.py ingest-off` to get 50,000 real products from OpenFoodFacts
2. **Customize**: Edit `seed_products.sql` to add your own products
3. **Integrate**: Use this database with your price comparison app

Enjoy! 🛒
