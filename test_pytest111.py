# # def t_addition():
# #     result=4+6
# #     assert result==5
#
# import httpx
# def test_one():
#     url="https://www.example.com/login"
#     data={
#         "username":"username",
#         "password":"12345"
#     }
#     response=httpx.post(url,json=data)
#     assert response.status_code==200
#     assert "token" in response.json()
#
import httpx

def test_status_code():
    response = httpx.get("https://reqres.in/api/users/2")
    assert response.status_code == 200


def test_user_data():
    response = httpx.get("https://reqres.in/api/users/2")
    data = response.json()

    assert "data" in data
    assert data["data"]["id"] == 2
    assert data["data"]["email"] is not None