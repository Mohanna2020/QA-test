# from playwright.sync_api import expect
#
# def test_network(page):
#     page.on("request", lambda req:
#             print("url:",req.url))
#     page.on("request", lambda req:
#             print("method",req.method))
#     page.on("request", lambda req: print("type",req.resource_type))
#
#     page.goto("https://www.saucedemo.com")
# --------------------------------------------------------------
# #
# def test_two(page):
#     def my(res):
#         print("status",res.status)
#
#         if res.status >= 400:
#             print("woooow")
#         else:
#             print("great")
#     page.on("response",my)
#     page.goto("https://www.saucedemo.com")
# -----------------------------------------------
# def test_three(page):
#
#     def my(route):
#         if route.request.resource_type in ["image" , "stylesheet"]:
#             route.abort()
#         else:
#             route.fetch()
#             route.continue_()
#     page.route("route",my)
#     page.goto("https://www.saucedemo.com")
# ======================================================================

# def test_fout(page):
#     def my(route):
#
#         product={
#             "products": [
#                  {"id": 1, "name": "Laptop"},
#                  {"id": 2, "name": "Phone"},
#                  {"id": 3, "name": "Tablet"}
#                         ]
#                  }
#         route.fetch()
#         route.fulfill(json=product , status=200)
#
#     page.route("**/api/products",my)
#     page.goto("https://www.saucedemo.com")

    # ------------------------------------------------------
# def test_five(page):
#     def my(route):
#         response=route.fetch()
#         data=response.json()
#         data={
#              "products": [
#                  {"id": 1, "name": "Laptop"},
#                   {"id": 2, "name": "Phone"}
#              ]
#             }
#
#         route.fulfill(
#             json=data,
#             status=200
#
#         )
#
#     page.route("**/products",my)
#     page.goto("https://dummyjson.com/products")
#
# # -------------------------------------------------
#
# def test_sixs(page):
#     def my(route):
#         url=route.request.url
#         if "/product" in url :
#             print("product url:",url)
#         route.continue_()
#     page.route("**/*",my)
#     page.goto("https://dummyjson.com/products")
#-----------------------------------------------
# def test_seven(page):
#
#     def handel(route):
#         url=route.request.url
#         method=route.request.method
#
#         if "/product" in url and method=="GET":
#             print("result:",method)
#             print("result:", url)
#         route.continue_()
#
#     page.route("**/*",handel)
#     page.goto("https://dummyjson.com/products")
#_____________________________________________________
# def test_get_product(page):
#
#     response = page.request.get(
#         "https://dummyjson.com/products/10"
#     )
#
#     assert response.status == 200
#
#     data = response.json()
#
#     assert data["id"] == 10
#
#     assert data["price"] > 0
#
#-------------------------------------------------------------
# def test_nine(page):
#     response=page.request.get(
#             "https://dummyjson.com/products",
#         headers={
#             "Accept":"application/json"
#             },
#         params={
#             "limit" : 5
#                 }
#                             )
#
#     data=response.json()
#     assert response.status==200
#     assert len(data['products'])==5
#     for product in data["products"]:
#       print(product['title'])
#-----------------------------------------de

# def test_create(page):
#     response=page.request.post(
#         "https://dummyjson.com/products/add",
#         headers={
#             "content-type":"application/json"
#         },
#         json={
#             "title":"Gaming mouse",
#             "price":50,
#             "category":"Electronics"
#         }
#     )
#     assert response.status==201
#
#     data=response.json()
#
#     assert data['title']=="Gaming mouse"
#     assert data['category']=="Electronics"
#     assert data['price']==50
# ------------------------------------------------------------------------
# def test_patch(page):
#     response=page.request.patch(
#         "https://dummyjson.com/products/10",
#         json={
#             "price":75
#         }
#
#     )
#
#     assert response.status==200
#
#     data=response.json()
#
#     assert data['price']==75
#------------------------------------
# def test_delete(page):
#     response=page.request.delete(
#         "https://dummyjson.com/products/15"
#     )
#     assert response.status==200
#
#     data=response.json()
#     assert  data["isDeleted"]==True
# ----------------------------------------------------

