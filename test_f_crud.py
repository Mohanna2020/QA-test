# def test_one(page):
#     response=page.request.post(
#         "https://dummyjson.com/auth/login",
#         json={
#             "username":"emilys",
#             "password":"emilyspass"
#         }
#     )
#     assert response.status==200
#     data=response.json()
#     assert data['accessToken'] is not None
#     token=data["accessToken"]
#     response1=page.request.get(
#         "https://dummyjson.com/auth/me",
#         headres={
#             "Authorization":f"Bearer {token}"
#         }
#     )
#     assert response1.status==200
#     user=response1.json()
#     assert user['username']=="emilys"
# -----------------------------------------------------------------------------
#
# def test_two(page):
#     response=page.request.post(
#         "https://dummyjson.com/auth/login",
#         json={
#             "username":"emilys",
#             "password":"emilypass"
#         }
#     )
#     assert response.status==400
#     data=response.json()
#     assert 'message' in data
#------------------------------------------------------

# def test_three(page):
#
#     response1=page.request.get(
#         "https://dummyjson.com/auth/me",
#         headers={
#             "Authorization":"wrong token"
#         }
#     )
#     assert response1.status==401


