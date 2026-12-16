# Mutation results: windows

| ID | Op | File:line | Original -> mutated | Starter | Coverage-only | Expanded | Expanded killed by |
|----|----|-----------|---------------------|---------|---------------|----------|--------------------|
| M01 | ROR | pricing.py:2 | `if subtotal < 0:` -> `if subtotal <= 0:` | survived | survived | killed | 5 failing: test_order_total_worked_examples, test_premium_threshold_boundary |
| M02 | ROR | pricing.py:14 | `if subtotal < 0:` -> `if subtotal <= 0:` | survived | survived | killed | 4 failing: test_fee_below_threshold_does_not_depend_on_subtotal, test_order_total_worked_examples |
| M03 | ROR | pricing.py:4 | `if premium and subtotal >= 10000:` -> `if premium and subtotal > 10000:` | survived | survived | killed | 2 failing: test_order_total_worked_examples, test_premium_threshold_boundary |
| M04 | CRP | pricing.py:4 | `if premium and subtotal >= 10000:` -> `if premium and subtotal >= 10001:` | survived | survived | killed | 2 failing: test_order_total_worked_examples, test_premium_threshold_boundary |
| M05 | LCR | pricing.py:4 | `if premium and subtotal >= 10000:` -> `if premium or subtotal >= 10000:` | survived | killed | killed | 22 failing: test_complete_decision_table, test_discount_is_rounded_down |
| M06 | CRP | pricing.py:5 | `return 15` -> `return 16` | survived | killed | killed | 11 failing: test_complete_decision_table, test_order_total_worked_examples |
| M07 | CRP | pricing.py:7 | `return 10` -> `return 11` | survived | killed | killed | 12 failing: test_complete_decision_table, test_flags_are_passed_through_to_pricing |
| M08 | NEG | pricing.py:8 | `if coupon:` -> `if not coupon:` | survived | killed | killed | 25 failing: test_complete_decision_table, test_discount_is_rounded_down |
| M09 | CRP | pricing.py:9 | `return 5` -> `return 6` | survived | killed | killed | 17 failing: test_complete_decision_table, test_discount_is_rounded_down |
| M10 | LCR | pricing.py:6 | `if premium:` -> `if premium and subtotal > 0:` | survived | survived | killed | 2 failing: test_premium_threshold_boundary, test_zero_subtotal_is_valid |
| M11 | ROR | pricing.py:16 | `if subtotal >= 15000:` -> `if subtotal > 15000:` | survived | survived | killed | 7 failing: test_free_shipping_boundary, test_order_total_worked_examples |
| M12 | ROR | pricing.py:16 | `if subtotal >= 15000:` -> `if subtotal > 14999:` | equivalent | equivalent | equivalent |  |
| M13 | CRP | pricing.py:16 | `if subtotal >= 15000:` -> `if subtotal >= 14999:` | survived | survived | killed | 5 failing: test_free_shipping_boundary, test_order_total_worked_examples |
| M14 | LCR | pricing.py:18 | `if premium:` -> `if premium and not express:` | survived | survived | killed | 4 failing: test_complete_decision_table, test_flags_are_passed_through_to_pricing |
| M15 | CRP | pricing.py:19 | `return 500` -> `return 501` | survived | killed | killed | 19 failing: test_complete_decision_table, test_discount_is_rounded_down |
| M16 | CRP | pricing.py:21 | `return 1500` -> `return 1499` | survived | killed | killed | 9 failing: test_complete_decision_table, test_fee_below_threshold_does_not_depend_on_subtotal |
| M17 | CRP | pricing.py:22 | `return 1000` -> `return 999` | killed | killed | killed | 22 failing: test_complete_decision_table, test_discount_is_rounded_down |
| M18 | AOR | pricing.py:26 | `discount = subtotal * discount_rate(subtotal, premium, coupon) // 100` -> `discount = subtotal * discount_rate(subtotal, premium, coupon) / 100` | survived | survived | killed | 10 failing: test_discount_is_rounded_down, test_order_total_uses_quantity_times_unit_price |
| M19 | CRP | pricing.py:26 | `discount = subtotal * discount_rate(subtotal, premium, coupon) // 100` -> `discount = subtotal * discount_rate(subtotal, premium, coupon) // 101` | survived | survived | killed | 14 failing: test_discount_is_rounded_down, test_flags_are_passed_through_to_pricing |
| M20 | AOR | pricing.py:26 | `discount = subtotal * discount_rate(subtotal, premium, coupon) // 100` -> `discount = subtotal + discount_rate(subtotal, premium, coupon) // 100` | survived | killed | killed | 26 failing: test_discount_is_rounded_down, test_flags_are_passed_through_to_pricing |
| M21 | AOR | pricing.py:27 | `return subtotal - discount + shipping_fee(subtotal, premium, express)` -> `return subtotal + discount + shipping_fee(subtotal, premium, express)` | survived | survived | killed | 16 failing: test_discount_is_rounded_down, test_flags_are_passed_through_to_pricing |
| M22 | AOR | pricing.py:27 | `return subtotal - discount + shipping_fee(subtotal, premium, express)` -> `return subtotal - discount - shipping_fee(subtotal, premium, express)` | survived | killed | killed | 24 failing: test_discount_is_rounded_down, test_flags_are_passed_through_to_pricing |
| M23 | AOR | pricing.py:27 | `return subtotal - discount + shipping_fee(subtotal, premium, express)` -> `return subtotal - discount + shipping_fee(subtotal - discount, premium, express)` | survived | survived | killed | 2 failing: test_order_total_worked_examples, test_shipping_is_decided_by_original_subtotal_not_discounted_one |
| M24 | CRP | orders.py:5 | `self.stock = dict(stock)` -> `self.stock = stock` | survived | survived | killed | 1 failing: test_store_keeps_its_own_copy_of_the_initial_stock |
| M25 | NEG | orders.py:10 | `if order_id in self.orders:` -> `if order_id not in self.orders:` | killed | killed | killed | 36 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M26 | ROR | orders.py:12 | `if sku not in self.stock or quantity <= 0 or unit_price <= 0:` -> `if sku not in self.stock or quantity < 0 or unit_price <= 0:` | survived | survived | killed | 1 failing: test_non_positive_quantity_is_rejected |
| M27 | ROR | orders.py:12 | `if sku not in self.stock or quantity <= 0 or unit_price <= 0:` -> `if sku not in self.stock or quantity <= 0 or unit_price < 0:` | survived | survived | killed | 1 failing: test_non_positive_unit_price_is_rejected |
| M28 | LCR | orders.py:12 | `if sku not in self.stock or quantity <= 0 or unit_price <= 0:` -> `if sku not in self.stock and quantity <= 0 or unit_price <= 0:` | survived | killed | killed | 4 failing: test_non_positive_quantity_is_rejected, test_unknown_sku_is_rejected |
| M29 | ROR | orders.py:14 | `if quantity > self.stock[sku]:` -> `if quantity >= self.stock[sku]:` | survived | survived | killed | 2 failing: test_ordering_exactly_the_available_stock_is_allowed, test_stock_is_exhausted_by_earlier_orders |
| M30 | AOR | orders.py:16 | `total = order_total(quantity * unit_price, premium, coupon, express)` -> `total = order_total(quantity + unit_price, premium, coupon, express)` | survived | survived | killed | 9 failing: test_flags_are_passed_through_to_pricing, test_order_total_uses_quantity_times_unit_price |
| M31 | AOR | orders.py:17 | `self.stock[sku] -= quantity` -> `self.stock[sku] += quantity` | killed | killed | killed | 17 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M32 | CRP | orders.py:17 | `self.stock[sku] -= quantity` -> `self.stock[sku] -= 1` | killed | killed | killed | 14 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M33 | CRP | orders.py:18 | `self.orders[order_id] = {'sku': sku, 'quantity': quantity,` -> `self.orders[order_id] = {'sku': order_id, 'quantity': quantity,` | survived | killed | killed | 10 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M34 | CRP | orders.py:18 | `self.orders[order_id] = {'sku': sku, 'quantity': quantity,` -> `self.orders[order_id] = {'sku': sku, 'quantity': 1,` | survived | survived | killed | 7 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M35 | CRP | orders.py:19 | `'total': total, 'status': 'PLACED'}` -> `'total': 0, 'status': 'PLACED'}` | survived | survived | killed | 7 failing: test_flags_are_passed_through_to_pricing, test_ship_and_cancel_keep_the_other_order_fields |
| M36 | CRP | orders.py:19 | `'total': total, 'status': 'PLACED'}` -> `'total': total, 'status': 'SHIPPED'}` | survived | killed | killed | 16 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M37 | ROR | orders.py:24 | `if order['status'] != 'PLACED':` -> `if order['status'] == 'CANCELLED':` | survived | killed | killed | 1 failing: test_shipped_order_cannot_be_shipped_again |
| M38 | CRP | orders.py:26 | `order['status'] = 'SHIPPED'` -> `order['status'] = 'CANCELLED'` | survived | survived | killed | 4 failing: test_full_happy_path_place_then_ship, test_orders_are_processed_independently |
| M39 | ROR | orders.py:30 | `if order['status'] != 'PLACED':` -> `if order['status'] == 'CANCELLED':` | survived | survived | killed | 1 failing: test_shipped_order_cannot_be_cancelled |
| M40 | ROR | orders.py:30 | `if order['status'] != 'PLACED':` -> `if order['status'] == 'PLACED':` | survived | killed | killed | 9 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M41 | AOR | orders.py:32 | `self.stock[order['sku']] += order['quantity']` -> `self.stock[order['sku']] -= order['quantity']` | survived | killed | killed | 6 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M42 | CRP | orders.py:32 | `self.stock[order['sku']] += order['quantity']` -> `self.stock[order['sku']] += 1` | survived | survived | killed | 5 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancel_restores_stock_only_for_the_ordered_sku |
| M43 | CRP | orders.py:33 | `order['status'] = 'CANCELLED'` -> `order['status'] = 'PLACED'` | survived | killed | killed | 5 failing: test_cancel_moves_placed_order_to_cancelled_and_restores_stock, test_cancelled_order_cannot_be_shipped |

| Suite | Killed | Survived (non-equiv.) | Equivalent | Invalid | Timeout | Score |
|-------|-------:|---------------------:|-----------:|--------:|--------:|------:|
| starter | 4 | 38 | 1 | 0 | 0 | 9.5% |
| coverage_only | 20 | 22 | 1 | 0 | 0 | 47.6% |
| expanded | 42 | 0 | 1 | 0 | 0 | 100.0% |
