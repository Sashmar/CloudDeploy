from fastapi import FastAPI

app = FastAPI(
    title= 'CloudDeploy API',
    description= 'Automated Cloud Deployment Project',
    version= '1.0.0',
)

@app.get('/')
def home():
    return {
        'message': 'Welcome to CloudDeploy!',
        'status' : 'Application is running'
    }

@app.get('/health')
def heatlth_check():
    return {
        'status' : 'healthy'
    }

@app.get('/version')
def version():
    return {
        'status': '1.0.0'
    }

