# def test_crud(page):
#     response=page.request.get(
#         "https://dummyjson.com/products/222222222"
#     )
#     assert response.status==404
#     data=response.json()
#
#     assert 'message' in data

#-------------------------------------------------------------------------

# import pytest
#
# @pytest.mark.parametrize(
#     "product_id , expected_status",
#     [
#         (1,200),
#         (2,200),
#         (9999999999999999,404)
#     ]
#     )
# def test_status_code(page,product_id, expected_status):
#     response=page.request.get(
#         f"https://dummyjson.com/products/{product_id}"
#     )
#     assert response.status==expected_status
# -------------------------------------------------------------------------
# import pytest
#
# @pytest.mark.parametrize(
#     "product_id,expected_status , expected_element",
#     [
#         (1,200,'title'),
#         (2,200,'price'),
#         (999999999999,404,'message')
#     ]
# )
# def test_one(page,product_id,expected_status, expected_element):
#     response=page.request.get(
#         f"https://dummyjson.com/products/{product_id}"
#     )
#     assert response.status==expected_status
#     data=response.json()
#     assert expected_element in data
#
# --------
# import pytest
# @pytest.mark.parametrize(
#     "product_id,expected_status,expected_element , price1",
#     [
#         (1,200,"title",9.99),
#         (2,200,"price",19.99),
#         (99999999999,404,"message",None)
#     ]
# )
# def test_two(page,product_id,expected_status,expected_element,price1):
#     response=page.request.get(
#         f"https://dummyjson.com/products/{product_id}"
#     )
#     assert response.status==expected_status
#
#     data=response.json()
#     assert expected_element in data
#     assert data['price'] == price1
# ------------------------------------------------------------------------------
# def test_login(page):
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
#
#     token=data['accessToken']
#
#     response1=page.request.get(
#         "https://dummyjson.com/auth/me",
#         headers={
#             "Authorization":f"Bearer {token}"
#         }
#     )
#     assert response1.status==200
#     usr=response1.json()
#     assert usr['username']=="emilys"
# ------------------------------------------------------------------------
# def test_five(page):
#     response=page.request.post(
#         "https://dummyjson.com/auth/login",
#         json={
#             "username":"emilys",
#             "password":"emilyspassss"
#         }
#     )
#     assert response.status==400
#     data=response.json()
#     assert 'message' in data
#     # user=response.json()
#     # assert user['accessToken'] is not None
#     # token=user["accessToken"]
#     #
#     # response1=page.request.get(
#     #     "https://dummyjson.com/auth/me",
#     #     headers={
#     #         "Authorization":"Bearer token"
#     #     }
#     # )
#     # assert response1.status==401

