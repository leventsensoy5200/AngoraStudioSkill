import unittest
from select_hero import entries, lookup, normalize


class CatalogTests(unittest.TestCase):
    def test_row_count(self):
        self.assertEqual(len(entries()), 159)

    def test_categories(self):
        self.assertEqual(len({row['category'] for row in entries()}), 14)

    def test_hero_count(self):
        self.assertEqual(len({row['hero'] for row in entries()}), 143)

    def test_interactions(self):
        self.assertEqual(len({row['interaction'] for row in entries()}), 135)

    def test_shape_and_uniqueness(self):
        rows = entries()
        self.assertEqual(len({normalize(row['sector']) for row in rows}), len(rows))
        for row in rows:
            self.assertEqual(set(row), {'category','sector','hero','interaction'})
            self.assertTrue(all(isinstance(v, str) and v.strip() for v in row.values()))

    def test_barber(self):
        self.assertEqual(lookup('Erkek berberi')[0]['hero'], 'Brutalist + Typography')

    def test_turkish_case(self):
        self.assertEqual(lookup('  İÇ   MİMARLIK  '), lookup('İç mimarlık'))

    def test_unknown(self):
        self.assertEqual(lookup('No such sector'), [])

    def test_empty(self):
        with self.assertRaises(ValueError):
            lookup('  ')
