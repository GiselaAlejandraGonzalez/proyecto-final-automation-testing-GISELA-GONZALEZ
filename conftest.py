import pytest      

@pytest.fixture
def post_data():
    return {
        "title": "Mi posteo de prueba",
        "body": "El contenido a postear.",
        "userId": 2
    }

@pytest.fixture
def put_data():
    return {
        "id": 1,
        "title": "Mi RE-posteo de prueba",
        "body": "El contenido a postear.",
        "userId": 2
    }
 
@pytest.fixture
def delete_data():
    return {
        "title": "Mi posteo de prueba",
        "body": "El contenido a postear.",
        "userId": 2
    }
@pytest.fixture
def api():
    from pages.posts_api_page import postsApi
    return postsApi()
