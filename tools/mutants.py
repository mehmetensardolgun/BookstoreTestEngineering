"""Mutant definitions for the controlled mutation experiment.

Every mutant is ONE textual change on ONE line of the corrected
implementation (tag ``corrected``).  Line numbers refer to that version.
Operator classes: ROR relational, AOR arithmetic, LCR logical/Boolean,
NEG negation of a condition, CRP constant replacement.
"""

M = []


def add(mid, path, line, old, new, op):
    M.append(dict(id=mid, file=path, line=line, old=old, new=new, op=op))


P = "bookstore/pricing.py"
O = "bookstore/orders.py"

add("M01", P, 2, "subtotal < 0", "subtotal <= 0", "ROR")          # discount: zero rejected
add("M02", P, 14, "subtotal < 0", "subtotal <= 0", "ROR")         # shipping: zero rejected
add("M03", P, 4, "subtotal >= 10000", "subtotal > 10000", "ROR")  # the original defect D1
add("M04", P, 4, "10000", "10001", "CRP")
add("M05", P, 4, "premium and subtotal", "premium or subtotal", "LCR")
add("M06", P, 5, "return 15", "return 16", "CRP")
add("M07", P, 7, "return 10", "return 11", "CRP")
add("M08", P, 8, "if coupon:", "if not coupon:", "NEG")
add("M09", P, 9, "return 5", "return 6", "CRP")
add("M10", P, 6, "if premium:", "if premium and subtotal > 0:", "LCR")
add("M11", P, 16, "subtotal >= 15000", "subtotal > 15000", "ROR")
add("M12", P, 16, "subtotal >= 15000", "subtotal > 14999", "ROR")
add("M13", P, 16, "15000", "14999", "CRP")
add("M14", P, 18, "if premium:", "if premium and not express:", "LCR")
add("M15", P, 19, "return 500", "return 501", "CRP")
add("M16", P, 21, "return 1500", "return 1499", "CRP")
add("M17", P, 22, "return 1000", "return 999", "CRP")
add("M18", P, 26, "// 100", "/ 100", "AOR")
add("M19", P, 26, "// 100", "// 101", "CRP")
add("M20", P, 26, "subtotal * discount_rate", "subtotal + discount_rate", "AOR")
add("M21", P, 27, "subtotal - discount", "subtotal + discount", "AOR")
add("M22", P, 27, "+ shipping_fee(subtotal,", "- shipping_fee(subtotal,", "AOR")
add("M23", P, 27, "shipping_fee(subtotal,", "shipping_fee(subtotal - discount,", "AOR")
add("M24", O, 5, "dict(stock)", "stock", "CRP")
add("M25", O, 10, "order_id in self.orders", "order_id not in self.orders", "NEG")
add("M26", O, 12, "quantity <= 0", "quantity < 0", "ROR")
add("M27", O, 12, "unit_price <= 0", "unit_price < 0", "ROR")
add("M28", O, 12, "sku not in self.stock or", "sku not in self.stock and", "LCR")
add("M29", O, 14, "quantity > self.stock[sku]", "quantity >= self.stock[sku]", "ROR")  # original D2
add("M30", O, 16, "quantity * unit_price", "quantity + unit_price", "AOR")
add("M31", O, 17, "-= quantity", "+= quantity", "AOR")
add("M32", O, 17, "-= quantity", "-= 1", "CRP")
add("M33", O, 18, "'sku': sku", "'sku': order_id", "CRP")
add("M34", O, 18, "'quantity': quantity", "'quantity': 1", "CRP")
add("M35", O, 19, "'total': total", "'total': 0", "CRP")
add("M36", O, 19, "'status': 'PLACED'", "'status': 'SHIPPED'", "CRP")
add("M37", O, 24, "!= 'PLACED'", "== 'CANCELLED'", "ROR")
add("M38", O, 26, "'SHIPPED'", "'CANCELLED'", "CRP")
add("M39", O, 30, "!= 'PLACED'", "== 'CANCELLED'", "ROR")  # the original defect D3
add("M40", O, 30, "!= 'PLACED'", "== 'PLACED'", "ROR")
add("M41", O, 32, "+= order['quantity']", "-= order['quantity']", "AOR")
add("M42", O, 32, "+= order['quantity']", "+= 1", "CRP")
add("M43", O, 33, "'CANCELLED'", "'PLACED'", "CRP")

MUTANTS = M

# Manual equivalence judgements, filled in after the first run by inspecting
# each surviving mutant.  A mutant is only listed here with a justification;
# surviving mutants that are not listed are treated as NON-equivalent.
EQUIVALENT = {
    "M12": "Subtotals are integers (task statement), so 'subtotal > 14999' and "
           "'subtotal >= 15000' accept exactly the same inputs.",
}
