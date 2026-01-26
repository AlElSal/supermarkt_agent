-- Seed data for supermarket stores in Berlin

INSERT INTO store (chain, store_name, street, house_number, postal_code, city, lat, lon) VALUES
('LIDL', 'LIDL Lichterfelde', 'Wismarer Straße', '35', '12207', 'Berlin-Lichterfelde', 52.4305, 13.3195),
('LIDL', 'LIDL Lichterfelde Süd', 'Hindenburgdamm', '94', '12203', 'Berlin-Lichterfelde', 52.4189, 13.3142),
('LIDL', 'LIDL Steglitz', 'Schloßstraße', '1', '12163', 'Berlin-Steglitz', 52.4567, 13.3267),
('KAUFLAND', 'Kaufland Lichterfelde', 'Ostpreußendamm', '60', '12207', 'Berlin-Lichterfelde', 52.4298, 13.3289),
('EDEKA', 'EDEKA Center Steglitz', 'Schloßstraße', '1', '12163', 'Berlin-Steglitz', 52.4567, 13.3267),
('EDEKA', 'EDEKA Groß Lichterfelde', 'Ferdinandstraße', '31-35', '12209', 'Berlin-Lichterfelde', 52.4178, 13.3245),
('ALDI_NORD', 'ALDI Nord Steglitz', 'Bismarckstraße', '17', '12169', 'Berlin-Steglitz', 52.4512, 13.3423),
('ALDI_NORD', 'ALDI Nord Zehlendorf', 'Sundgauer Straße', '83-85', '14169', 'Berlin-Zehlendorf', 52.4389, 13.2567);
