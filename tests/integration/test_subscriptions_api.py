def test_get_plans_public(client):
    # Ensure plans are seeded (conftest creates empty DB, so we might need to seed)
    # But wait, our usage code expects plans.
    # We should run the seed logic in conftest or here. 
    # For now, let's just create a plan manually in the test if needed, 
    # or better, hit the endpoint and see if it returns empty list (valid)
    response = client.get("/subscriptions/plans")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_usage_tracking_flow(client, normal_user_token):
    headers = {"Authorization": f"Bearer {normal_user_token}"}
    
    # Check initial usage
    resp = client.get("/subscriptions/usage", headers=headers)
    assert resp.status_code == 200
    initial_usage = resp.json()["current_month_usage"]
    
    # Make a tax calculation
    tax_payload = {"annual_income": 1200000, "regime": "new", "age": 30}
    resp = client.post("/tax/calculate-income", json=tax_payload, headers=headers)
    assert resp.status_code == 200
    
    # Check usage incremented
    resp = client.get("/subscriptions/usage", headers=headers)
    assert resp.json()["current_month_usage"] == initial_usage + 1
