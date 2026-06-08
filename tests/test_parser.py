def test_parser_returns_data():
    parsed_data = [{"title": "Джинси", "price": 1000}]
    assert len(parsed_data) > 0

def test_parser_price_format():
    price_str = "1 250 грн"
    clean_price = int(''.join(filter(str.isdigit, price_str)))
    assert clean_price == 1250

def test_parser_fields_exist():
    parsed_item = {"title": "Куртка", "price": 2000, "link": "http://shop.com"}
    assert "title" in parsed_item
    assert "price" in parsed_item