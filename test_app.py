import unittest

from app import app, events_db

class TestEventsApp(unittest.TestCase):

    def setUp(self):

        self.client = app.test_client()
        app.testing = True

    def test_found_event_new_year(self):

        response = self.client.post('/', data={'date': '01-01'})
        self.assertIn('Новый год', response.data.decode('utf-8'))


    def test_found_event_victory_day(self):

        response = self.client.post('/', data={'date': '09-05'})
        self.assertIn('День Победы', response.data.decode('utf-8'))

    def test_found_event_womens_day(self):

        response = self.client.post('/', data={'date': '08-03'})
        self.assertIn('Международный женский день', response.data.decode('utf-8'))


    def test_invalid_format_slash(self):

        response = self.client.post('/', data={'date': '09/05'})
        self.assertIn('Неверный формат', response.data.decode('utf-8'))

    def test_invalid_format_letters(self):

        response = self.client.post('/', data={'date': 'девятое-мая'})
        self.assertIn('Неверный формат', response.data.decode('utf-8'))

    def test_empty_date(self):

        response = self.client.post('/', data={'date': ''})
        self.assertIn('Введите дату', response.data.decode('utf-8'))


    def test_wrong_day_32(self):

        response = self.client.post('/', data={'date': '32-01'})
        self.assertIn('Некорректные значения', response.data.decode('utf-8'))

    def test_wrong_month_13(self):

        response = self.client.post('/', data={'date': '01-13'})
        self.assertIn('Некорректные значения', response.data.decode('utf-8'))


    def test_database_has_keys(self):


        self.assertIn("01-01", events_db)
        self.assertIn("09-05", events_db)

    def test_database_keys_format(self):

        for key in events_db.keys():

            with self.subTest(key=key):

                self.assertEqual(len(key), 5,
                                 f"Ключ '{key}' имеет неправильную длину (должно быть 5)")

                self.assertEqual(key[2], '-',
                                 f"В ключе '{key}' на 3-й позиции должен быть дефис")


if __name__ == '__main__':

    unittest.main(verbosity=2)