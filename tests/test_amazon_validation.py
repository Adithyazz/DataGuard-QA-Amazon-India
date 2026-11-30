import pandas as pd
import pytest
from src.data_validation import validate_amazon_sales

def sample():
    return pd.DataFrame({
        "Order ID": ["100-0000000-0000001", "100-0000000-0000002"],
        "Date": ["04-30-22", "05-01-22"],
        "Status": ["Shipped", "Cancelled"],
        "Fulfilment": ["Amazon", "Merchant"],
        "Sales Channel": ["Amazon.in", "Amazon.in"],
        "ship-service-level": ["Standard", "Standard"],
        "Category": ["T-shirt", "Shirt"],
        "Qty": ["1", "0"],
        "currency": ["INR", "INR"],
        "Amount": ["647.62", "406.00"],
        "ship-city": ["MUMBAI", "HYDERABAD"],
        "ship-state": ["MAHARASHTRA", "TELANGANA"],
        "ship-country": ["IN", "IN"],
    })

def test_valid_amazon_sales():
    validate_amazon_sales(sample())

def test_missing_order_id_rejected():
    df=sample(); df.loc[0,"Order ID"]=None
    with pytest.raises(ValueError, match="missing Order ID"):
        validate_amazon_sales(df)

def test_invalid_date_rejected():
    df=sample(); df.loc[0,"Date"]="not-a-date"
    with pytest.raises(ValueError, match="invalid date"):
        validate_amazon_sales(df)

def test_negative_quantity_rejected():
    df=sample(); df.loc[0,"Qty"]="-1"
    with pytest.raises(ValueError, match="negative"):
        validate_amazon_sales(df)

def test_fractional_quantity_rejected():
    df=sample(); df.loc[0,"Qty"]="1.5"
    with pytest.raises(ValueError, match="whole numbers"):
        validate_amazon_sales(df)

def test_negative_amount_rejected():
    df=sample(); df.loc[0,"Amount"]="-12.00"
    with pytest.raises(ValueError, match="negative"):
        validate_amazon_sales(df)

def test_non_numeric_amount_rejected():
    df=sample(); df.loc[0,"Amount"]="abc"
    with pytest.raises(ValueError, match="non-numeric"):
        validate_amazon_sales(df)

def test_wrong_currency_rejected():
    df=sample(); df.loc[0,"currency"]="USD"
    with pytest.raises(ValueError, match="Expected INR"):
        validate_amazon_sales(df)

def test_wrong_country_rejected():
    df=sample(); df.loc[0,"ship-country"]="US"
    with pytest.raises(ValueError, match="Expected IN"):
        validate_amazon_sales(df)

def test_missing_required_column_rejected():
    df=sample().drop(columns=["Order ID"])
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_amazon_sales(df)
