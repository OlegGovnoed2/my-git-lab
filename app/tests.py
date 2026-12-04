from rest_framework.test import APITestCase
from .models import Item
class ItemAPITests(APITestCase):
    def setUp(self):self.item=Item.objects.create(name='Router',description='Lab',category='network')
    def test_v1_contract(self):
        r=self.client.get('/api/v1/items/');self.assertEqual(r.status_code,200);self.assertEqual(set(r.data[0]),{'id','name','description'})
    def test_v2_contract(self):
        r=self.client.get('/api/v2/items/');self.assertEqual(r.status_code,200);self.assertEqual(r.data[0]['category'],'network')
    def test_create_v1_visible_in_v2(self):
        r=self.client.post('/api/v1/items/',{'name':'Laptop','description':'Portable'});self.assertEqual(r.status_code,201)
        r=self.client.get('/api/v2/items/'+str(r.data['id'])+'/');self.assertEqual(r.data['category'],'general')
    def test_create_v2(self):
        r=self.client.post('/api/v2/items/',{'name':'Switch','category':'network'});self.assertEqual(r.status_code,201)
    def test_blank_name_rejected(self):
        self.assertEqual(self.client.post('/api/v2/items/',{'name':''}).status_code,400)
    def test_update_delete(self):
        url=f'/api/v2/items/{self.item.id}/'
        self.assertEqual(self.client.patch(url,{'category':'updated'}).status_code,200)
        self.assertEqual(self.client.delete(url).status_code,204)
        self.assertEqual(self.client.get(url).status_code,404)
    def test_schema(self):
        r=self.client.get('/api/schema/?format=json');self.assertEqual(r.status_code,200)
        self.assertIn('/api/v1/items/',r.data['paths']);self.assertIn('/api/v2/items/',r.data['paths'])
    def test_status(self):self.assertEqual(self.client.get('/status/').status_code,200)
