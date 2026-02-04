import unittest

from examples.example4 import *
from unittest.mock import patch, ANY

class TestMail(unittest.TestCase):

    @patch('smtplib.SMTP')
    def test_send_mail(self, mock_smtp):
        instance = mock_smtp.return_value
        send_email("smtp.example.com", 587, "mymail@gmail.com",
                   'othermail@gmail.com', 'theme', 'sample body')

        mock_smtp.assert_called_with("smtp.example.com", 587)
        instance.starttls.assert_called_with()
        instance.login.assert_called_with('mymail@gmail.com', 'MyPassword')
        instance.sendmail.assert_called_with('mymail@gmail.com', 'MyPassword', 'othermail@gmail.com')
        instance.quit.assert_called_with()