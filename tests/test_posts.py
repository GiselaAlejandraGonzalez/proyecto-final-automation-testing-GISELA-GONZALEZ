import pytest
import pytest_check as check
from pages.posts_api_page import postsApi
from utils.logger import logger

api = postsApi()

# 1. Prueba de Creación (Usa post_data)
def test_post_creation(post_data):
    logger.info("Test de POST")
    response = api.create_post(
        title=post_data["title"],
        body=post_data["body"],
        user_id=post_data["userId"]
    )
    check.equal(response.status_code, 201)
    check.is_in("id", response.json())

# 2. Prueba de Actualización (Usa put_data)
def test_post_update(put_data):
    logger.info("Test de PUT")
    response = api.put_post(
        title=put_data["title"],
        body=put_data["body"],
        user_id=put_data["userId"],
        post_id=put_data["id"]  # Sacamos el ID 1 que pusiste en la fixture
    )
    check.equal(response.status_code, 200)
    check.is_in("id", response.json())

# 3. Prueba de Eliminación (Usa delete_data o un ID directo)
def test_post_deletion(delete_data):
    logger.info("Test de DELETE")
    # Para borrar en JSONPlaceholder solo necesitas el ID numérico.
    # Como tu fixture delete_data no tiene un ID adentro, podemos pasarle un ID fijo como el 1.
    response = api.delete_post(post_id=1) 
    check.equal(response.status_code, 200)


