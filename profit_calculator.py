from decimal import Decimal, ROUND_UP, ROUND_HALF_UP

VERSION = "0.1.1"


def get_number(label, maximum=None):
    while True:
        try:
            value = Decimal(input(label))
            if not value.is_finite() or value < 0:
                raise ValueError
            if maximum is not None and value > maximum:
                raise ValueError
            return value
        except (ArithmeticError, ValueError):
            print("Please enter a valid positive number or zero.")


def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_profit(price, cost, packaging, commission,
                     transaction, shipping, discount, fixed_fee):
    values = (price, cost, packaging, commission,
              transaction, shipping, discount, fixed_fee)
    if any(not v.is_finite() or v < 0 for v in values):
        raise ValueError("All inputs must be finite and non-negative.")

    rate = (commission + transaction) / 100
    if rate >= 1:
        raise ValueError("Total fee rate must be below 100%.")
    if discount > price:
        raise ValueError("Discount cannot exceed selling price.")

    revenue = price - discount
    platform_fee = revenue * rate + fixed_fee
    total_cost = cost + packaging + shipping + platform_fee
    profit = revenue - total_cost
    margin = profit / revenue * 100 if revenue > 0 else None

    break_even = (
        discount + (cost + packaging + shipping + fixed_fee) / (1 - rate)
    ).quantize(Decimal("0.01"), rounding=ROUND_UP)

    return {
        "revenue": money(revenue),
        "platform_fee": money(platform_fee),
        "total_cost": money(total_cost),
        "net_profit": money(profit),
        "profit_margin": money(margin) if margin is not None else None,
        "break_even_price": break_even,
    }


def main():
    print("=" * 45)
    print("Small Business E-Commerce Toolkit")
    print("Product Cost & Profit Calculator")
    print(f"Version: {VERSION}")
    print("Currency: MYR")
    print("=" * 45)

    try:
        price = get_number("Selling price (RM): ")
        cost = get_number("Product cost (RM): ")
        packaging = get_number("Packaging cost (RM): ")
        commission = get_number("Commission (%): ", 100)
        transaction = get_number("Transaction fee (%): ", 100)
        shipping = get_number("Seller shipping cost (RM): ")
        discount = get_number("Seller discount (RM): ", price)
        fixed_fee = get_number("Other fixed fees (RM): ")

        result = calculate_profit(
            price, cost, packaging, commission,
            transaction, shipping, discount, fixed_fee
        )
        margin = result["profit_margin"]
        margin_text = "N/A" if margin is None else f"{margin}%"

        print("\n--- Profit Summary ---")
        print(f"Net revenue: RM{result['revenue']}")
        print(f"Platform fees: RM{result['platform_fee']}")
        print(f"Total cost: RM{result['total_cost']}")
        print(f"Net profit: RM{result['net_profit']}")
        print(f"Profit margin: {margin_text}")
        print(f"Break-even price: RM{result['break_even_price']}")

    except (ValueError, ArithmeticError) as error:
        print(f"Error: {error}")
    except (EOFError, KeyboardInterrupt):
        print("\nCalculation cancelled.")


if __name__ == "__main__":
    main()
