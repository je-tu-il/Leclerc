# -*- coding: utf-8 -*-
"""Leclerc Drive & Basket Price Comparator Engine"""
def compare_baskets(basket_items, store_catalog):
    total_store = 0.0
    missing = []
    for item in basket_items:
        name = item.get("name")
        qty = item.get("qty", 1)
        if name in store_catalog:
            total_store += store_catalog[name] * qty
        else:
            missing.append(name)
    return {
        "total_cost": round(total_store, 2),
        "missing_items": missing,
        "items_count": len(basket_items)
    }
