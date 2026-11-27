from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Static Files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# ==========================
# Products
# ==========================

products = [

    {
        "id": 1,
        "name": "گردنبند",
        "price": "238,000",
        "category": "گردنبند",
        "image": "product1.jpg"
    },

    {
        "id": 2,
        "name": "گردنبند چیلی",
        "price": "198,000",
        "category": "گردنبند",
        "image": "product2.jpg"
    },

    {
        "id": 3,
        "name": "گردنبند مروارید و ستاره",
        "price": "298,000",
        "category": "گردنبند",
        "image": "product3.jpg"
    },

    {
        "id": 4,
        "name": "گردنبند ساحلی",
        "price": "298,000",
        "category": "گردنبند",
        "image": "product4.jpg"
    },

    {
        "id": 5,
        "name": "گردنبند سفید",
        "price": "198,000",
        "category": "گردنبند",
        "image": "product6.jpg"
    },

    {
        "id": 6,
        "name": "آویز گوشی",
        "price": "198,000",
        "category": "انواع آویز",
        "image": "product7.jpg"
    },

    {
        "id": 7,
        "name": "دستبند برگ",
        "price": "69,000",
        "category": "دستبند",
        "image": "product8.jpg"
    },

    {
        "id": 8,
        "name": "پابند ستاره دریایی",
        "price": "198,000",
        "category": "پابند",
        "image": "product9.jpg"
    },

    {
        "id": 9,
        "name": "گردنبند صدف",
        "price": "298,000",
        "category": "گردنبند",
        "image": "product10.jpg"
    },

    {
        "id": 10,
        "name": "آویز گوشی",
        "price": "110,000",
        "category": "انواع آویز",
        "image": "product11.jpg"
    },

    {
        "id": 11,
        "name": "آویز گوشی",
        "price": "158,000",
        "category": "انواع آویز",
        "image": "product12.jpg"
    }

]

# ==========================
# Home
# ==========================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    
    return templates.TemplateResponse(
        request=request,
        name="shop.html",
        context={
            "products": products
        }
    )

# ==========================
# Category
# ==========================

@app.get("/category/{category}", response_class=HTMLResponse)
async def category_page(request: Request, category: str):

    filtered_products = [
        product
        for product in products
        if product["category"] == category
    ]

    return templates.TemplateResponse(
        request=request,
        name="shop.html",
        context={
            "products": filtered_products
        }
    )
