import pytest
import json

@pytest.mark.api
def test_get_all_users(api_request):

    response = api_request.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    print("\nStatus Code:", response.status)
    print(json.dumps(response.json(), indent=4))

    assert response.status == 200

    users = response.json()

    assert len(users) == 10
    assert users[0]["id"] == 1



@pytest.mark.api
def test_get_single_user(api_request):

    response = api_request.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    print("\nStatus Code:", response.status)
    print(json.dumps(response.json(), indent=4))

    assert response.status == 200

    user = response.json()

    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"


@pytest.mark.api
def test_create_post(api_request):

    payload = {
        "title": "Playwright API",
        "body": "Learning API Testing",
        "userId": 1
    }

    response = api_request.post(
        "https://jsonplaceholder.typicode.com/posts",
        data=payload
    )

    print("\nStatus Code:", response.status)
    print(json.dumps(response.json(), indent=4))

    assert response.status == 201

    body = response.json()

    assert body["title"] == "Playwright API"
    assert body["body"] == "Learning API Testing"
    assert body["userId"] == 1



@pytest.mark.api
def test_update_post(api_request):

    payload = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Body",
        "userId": 1
    }

    response = api_request.put(
        "https://jsonplaceholder.typicode.com/posts/1",
        data=payload
    )

    print("\nStatus Code:", response.status)
    print(json.dumps(response.json(), indent=4))

    assert response.status == 200

    body = response.json()

    assert body["title"] == "Updated Title"
    assert body["body"] == "Updated Body"



@pytest.mark.api
def test_delete_post(api_request):

    response = api_request.delete(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    print("\nStatus Code:", response.status)

    assert response.status == 200