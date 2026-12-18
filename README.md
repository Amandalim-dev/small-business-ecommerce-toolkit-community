# Small Business E-Commerce Toolkit

A lightweight toolkit designed to help small
e-commerce businesses manage costs, improve
profitability, and simplify daily operations,
with a focus on Southeast Asia.

## Project Status

- Current version: v0.1.1
- Development stage: Early development
- License: MIT
- Automated unit tests: 8 passed

## Available Features

### Product Cost & Profit Calculator

- Product purchasing cost
- Packaging cost
- Marketplace commission
- Transaction fees
- Seller shipping costs
- Seller-funded discounts
- Other fixed fees
- Estimated profit calculation
- Profit margin calculation
- Break-even selling price
- Invalid input validation

## Requirements

- Python 3.12 recommended
- No external Python packages required
- No API keys required

## Getting Started

Download profit_calculator.py and run:

    python3 profit_calculator.py

Enter the requested product costs, selling
price, discounts, and applicable fees.

## Example

Currency: MYR

| Input | Value |
|---|---:|
| Selling price | RM25.00 |
| Product cost | RM8.00 |
| Packaging cost | RM1.00 |
| Commission | 10% |
| Transaction fee | 2% |
| Seller shipping | RM2.00 |
| Seller discount | RM2.00 |
| Other fixed fees | RM0.50 |

### Expected Results

| Output | Value |
|---|---:|
| Net revenue | RM23.00 |
| Platform fees | RM3.26 |
| Total cost | RM14.26 |
| Estimated net profit | RM8.74 |
| Profit margin | 38.00% |
| Break-even price | RM15.07 |

## Automated Testing

Run the test suite using:

    python3 -m unittest discover -v

GitHub Actions automatically runs Python
syntax checks and unit tests on updates
to the main branch and pull requests.

## Calculation Assumptions

Percentage-based fees are calculated on
revenue after seller-funded discounts.

Costs and fixed fees are entered per item.
Profit margins are calculated before
rounding. Zero-revenue margins display N/A.

Actual marketplace fees, taxes, and
rounding rules may differ.

## Privacy

The calculator runs locally and does not
require marketplace credentials or customer
information.

Do not commit passwords, API keys, access
tokens, or confidential business records.

## Development Roadmap

- [x] Product profit calculator
- [x] Input validation
- [x] Automated unit tests
- [x] GitHub Actions integration
- [ ] Inventory data validation
- [ ] Batch product costing
- [ ] CSV and Excel integration
- [ ] Marketplace listing preparation
- [ ] Reusable automation templates

## Disclaimer

This project provides estimated business
calculations. Marketplace-specific fee
rules have not yet been independently
validated.

## License

MIT License. See LICENSE for details.
