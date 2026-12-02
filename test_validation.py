"""Database-independent checks. Run: python -m unittest discover -s tests -v"""
import unittest
from unittest.mock import patch
import pymysql
from app import app, validate

VALID = dict(title='Research on NLP', description='Build a text classifier.',
             research_area='AI', faculty_name='Dr. Example', department='CS',
             required_skills='Python, NLP', available_positions=2,
             application_deadline='2027-12-31', status='Open')


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_valid_record(self):
        clean, errors = validate(VALID)
        self.assertFalse(errors)
        self.assertEqual(clean['application_deadline'].isoformat(), '2027-12-31')

    def test_required_fields(self):
        for field in VALID:
            with self.subTest(field=field):
                record = dict(VALID)
                del record[field]
                self.assertIn(field, validate(record)[1])

    def test_invalid_positions(self):
        for value in [0, -1, 1.5, True, '2', 10001, None]:
            with self.subTest(value=value):
                self.assertIn('available_positions', validate(dict(VALID, available_positions=value))[1])

    def test_invalid_dates(self):
        for value in ['2027-02-29', '2026-2-03', '0001-01-01', 'tomorrow', None, 123]:
            self.assertIn('application_deadline', validate(dict(VALID, application_deadline=value))[1])

    def test_leap_day(self):
        self.assertFalse(validate(dict(VALID, application_deadline='2028-02-29'))[1])

    def test_blank_and_length(self):
        for value in ['  ', 'x' * 201]:
            self.assertIn('title', validate(dict(VALID, title=value))[1])

    def test_status_case(self):
        self.assertIn('status', validate(dict(VALID, status='open'))[1])

    def test_reject_unknown_fields(self):
        self.assertIn('unknown_fields', validate(dict(VALID, id=1))[1])

    def test_invalid_json_returns_400_without_database(self):
        with patch('app.connect_db') as connection:
            for body in ['{', '[]', 'null', '{}']:
                response = self.client.post('/api/opportunities', data=body, content_type='application/json')
                self.assertEqual(response.status_code, 400)
            connection.assert_not_called()

    def test_database_failure_returns_safe_500(self):
        with patch('app.connect_db', side_effect=pymysql.OperationalError('PRIVATE DATABASE DETAIL')):
            response = self.client.get('/api/opportunities')
            self.assertEqual(response.status_code, 500)
            self.assertNotIn('PRIVATE DATABASE DETAIL', response.get_data(as_text=True))

    def test_unknown_route_is_json_404(self):
        response = self.client.get('/api/unknown')
        self.assertEqual(response.status_code, 404)
        self.assertTrue(response.is_json)

    def test_frontend_assets(self):
        for path in ['/', '/static/styles.css', '/static/app.js']:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200)
            response.close()


if __name__ == '__main__':
    unittest.main()
