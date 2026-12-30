"""Shipping fee pipeline. Rules run in order; each may adjust the running fee."""
import math


def base(o):
    kg = max(1, math.ceil(o["weight"]))
    return 14.0 + 4.0 * (kg - 1) if o["international"] else 5.0 + 1.5 * (kg - 1)


def r01_base(o, fee):
    return base(o)


def r02_light_parcel_promo(o, fee):
    return fee - 1.0 if o["weight"] < 0.5 else fee


def r03_light_parcel_promo_ended(o, fee):
    return fee + 1.0 if o["weight"] <= 0.5 else fee


def r04_free_shipping(o, fee):
    return 0.0 if not o["international"] and o["total"] >= 100 else fee


def r05_express(o, fee):
    return fee * 1.8 if o["express"] else fee


def r06_hazmat(o, fee):
    return fee + 9.0 if o["hazardous"] else fee


def r07_hazmat_not_free(o, fee):
    if o["hazardous"] and not o["international"] and o["total"] >= 100:
        return base(o) * (1.8 if o["express"] else 1.0) + 9.0
    return fee


def r08_heavy_surcharge(o, fee):
    return fee + 3.0 if o["weight"] > 20 else fee


def r09_heavy_surcharge_waived(o, fee):
    return fee - 3.0 if o["weight"] > 20 and not o["express"] else fee


def r10_heavy_surcharge_waived_express(o, fee):
    return fee - 5.4 if o["weight"] > 20 and o["express"] else fee


def r11_large_order_discount(o, fee):
    return fee * 0.95 if o["total"] >= 500 else fee


def r12_large_order_discount_removed(o, fee):
    return fee / 0.95 if o["total"] >= 500 and not o["international"] else fee


def r13_never_negative(o, fee):
    return max(0.0, fee)


def r14_round(o, fee):
    return round(fee + 1e-9, 2)


RULES = [r01_base, r02_light_parcel_promo, r03_light_parcel_promo_ended, r04_free_shipping,
         r05_express, r06_hazmat, r07_hazmat_not_free, r08_heavy_surcharge,
         r09_heavy_surcharge_waived, r10_heavy_surcharge_waived_express,
         r11_large_order_discount, r12_large_order_discount_removed, r13_never_negative, r14_round]


def fee(order):
    amount = 0.0
    for rule in RULES:
        amount = rule(order, amount)
    return amount
