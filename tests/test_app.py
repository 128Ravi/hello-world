import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# Test 1: Check application status
def test_home_status(client):

    response = client.get("/")

    assert response.status_code == 200


# Test 2: Check Hello World heading
def test_hello_world_text(client):

    response = client.get("/")

    assert b"Hello World!" in response.data


# Test 3: Check welcome message
def test_welcome_message(client):

    response = client.get("/")

    assert b"Welcome to My Beautiful Flask Application" in response.data


# Test 4: Check CSS file integration
def test_css_file(client):

    response = client.get("/")

    assert b"style.css" in response.data

    css_response = client.get("/static/style.css")

    assert css_response.status_code == 200


# Test 5: Check HTML content
def test_html_content(client):

    response = client.get("/")

    assert b"<html" in response.data.lower()

    assert b"</html>" in response.data.lower()


# Test 6: Check application button
def test_button(client):

    response = client.get("/")

    assert b"Explore More" in response.data


# Test 7: Check animated background CSS
def test_background_animation(client):

    response = client.get("/static/style.css")

    assert response.status_code == 200

    assert b"gradientAnimation" in response.data