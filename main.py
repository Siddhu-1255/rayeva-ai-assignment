from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Rayeva AI System Running"}


# MODULE 1
@app.post("/product-category")
def category(product_name: str, description: str):

    category = "Sustainable Products"

    seo_tags = [
        "eco friendly",
        "sustainable",
        "green product"
    ]

    filters = [
        "plastic free",
        "compostable"
    ]

    return {
        "product": product_name,
        "category": category,
        "seo_tags": seo_tags,
        "filters": filters
    }


# MODULE 4  ← hya khali paste karaycha
@app.post("/whatsapp-support")
def support(message: str):

    if "order" in message:
        return {
            "intent": "order_status",
            "response": "Your order will arrive soon."
        }

    elif "return" in message:
        return {
            "intent": "return_request",
            "response": "Please share your order ID to start a return."
        }

    else:
        return {
            "intent": "general_query",
            "response": "Our support team will help you."
        }