def test_get_entities(test_client):
    res = test_client.get("/entities/")
    assert res.status_code == 200
    assert "Toy Story Mania!" in res.content.decode("utf-8")
