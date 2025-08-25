from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
class SignUpPageTest(TestCase):
    username = 'mahd_i'
    fname = 'mahdi'
    lname = 'hamzei'
    email = 'hamzei8434@gmail.com'
    age = 19
    
    def test_signup_url(self):
        response = self.client.get('/accounts/signup/')
        self.assertEqual(response.status_code,200)
    
    def test_signup_url_by_url(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code,200)
    
    def test_signup_form(self):
        user = get_user_model().objects.create(
            username = self.username,
            first_name = self.fname,
            last_name = self.lname,
            email = self.email,
            age = self.age,
        )
        self.assertEqual(get_user_model().objects.all().count(),1)
        
        self.assertEqual(user.username,self.username)
        self.assertEqual(user.first_name, self.fname)
        self.assertEqual(user.last_name, self.lname)
        self.assertEqual(user.email, self.email)
        self.assertEqual(user.age, self.age)
    
        