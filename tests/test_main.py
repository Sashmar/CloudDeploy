from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home_endpoint():
    response = client.get('/')

    assert response.status_code == 200
    assert response.json() == {
        'message': 'Welcome to CloudDeploy!',
        'status': 'Application is running'
    }


def test_health_endpoint():
    response = client.get('/health')


    assert response.status_code == 200
    assert response.json() == {
        'status' : 'healthy'
    }


def test_version_endpoint():
    response = client.get('/version')
    
    assert response.status_code == 200
    assert response.json() == {
        'status': '1.0.0'
    }