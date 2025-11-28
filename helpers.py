def get_all_ingredient_ids(api_session):
    resp = api_session.get(f"{BASE_URL}/api/ingredients")
    data = resp.json().get("data", [])
    return [item["_id"] for item in data]

def create_order_via_api(api_session, ingredients):
    resp = api_session.post(f"{BASE_URL}/api/orders", json={"ingredients": ingredients})
    return resp.json().get("order", {}).get("number")