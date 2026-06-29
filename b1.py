# from fastapi import FastAPI
# app = FastAPI()
# products = [
#     {"id": 1, "name": "Laptop Dell", "price": 15000000},
#     {"id": 2, "name": "Chuột Logitech", "price": 350000},
#     {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
# ]
# @app.get("/products/product_id")
# def get_product_detail(product_id: int):
#     for product in products:
#         if product["id"] == product_id:
#             return product

#     return {
#         "message": "Không tìm thấy sản phẩm"
#     }


# Phân tích :
# - khi gọi GET /products/1 bị trả về 404 vì không tìm thấy sản phẩm có ID là 1 
# - Đong code làm sai path Parameter là @app.get("/products/product_id")
# - /products/product_id vì cú pháp của path parmeter @app.get("/comics/{comic_id}") nên kiểu kia sai cú pháp 
# - Endpoint đúng cần sửa thành @app.get("/products/{product_id}")

from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get('/')
def get_root():
    return{
        "message":"OKOKOK"
    }
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
