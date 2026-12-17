# -*- coding: utf-8 -*-
"""Generate the UML class diagram for COMP3211 Assignment 2 Q1."""

W, H = 910, 790

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class Box:
    def __init__(self, name, cx, top, w, attrs, ops):
        self.name, self.cx, self.top, self.w = name, cx, top, w
        self.attrs, self.ops = attrs, ops
        self.h = 30 + (len(attrs) * 21 + 10) + (len(ops) * 21 + 10)
        self.left = cx - w / 2
        self.right = cx + w / 2
        self.bottom = top + self.h

    def svg(self):
        x, y, w, h = self.left, self.top, self.w, self.h
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.6"/>']
        out.append(f'<text x="{self.cx}" y="{y+21}" text-anchor="middle" font-size="17" font-weight="bold" fill="#111">{esc(self.name)}</text>')
        # header separator
        y1 = y + 30
        out.append(f'<line x1="{x}" y1="{y1}" x2="{x+w}" y2="{y1}" stroke="#1a1a1a" stroke-width="1.2"/>')
        ty = y1 + 17
        for a in self.attrs:
            out.append(f'<text x="{x+12}" y="{ty}" font-size="15" fill="#111">{esc(a)}</text>')
            ty += 21
        y2 = y1 + len(self.attrs) * 21 + 8
        out.append(f'<line x1="{x}" y1="{y2}" x2="{x+w}" y2="{y2}" stroke="#1a1a1a" stroke-width="1.2"/>')
        ty = y2 + 17
        for o in self.ops:
            out.append(f'<text x="{x+12}" y="{ty}" font-size="15" fill="#111">{esc(o)}</text>')
            ty += 21
        return "\n".join(out)

customer = Box("Customer", 450, 24, 250, ["phoneNumber", "address"], ["placeOrder()"])
person   = Box("Person",   250, 215, 200, ["name"], [])
company  = Box("Company",  660, 215, 270, ["governmentRegistrationNo"], [])
order    = Box("Order",    450, 405, 250, ["date"], ["addItem()"])
item     = Box("OrderItem",450, 590, 250, ["quantity", "priceAtCreation"], [])
product  = Box("Product",  765, 590, 240, ["name", "price", "quantityInStock"], ["updatePrice()", "updateStock()"])

parts = []
parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">')
parts.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
parts.append('<defs><marker id="tri" markerWidth="18" markerHeight="16" refX="9" refY="15" orient="auto">'
             '<path d="M1,15 L9,1 L17,15 z" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.4"/></marker></defs>')

# ---- generalization: Person -> Customer
parts.append(f'<polyline points="{person.cx},{person.top} {person.cx},180 390,180 390,{customer.bottom+13}" fill="none" stroke="#1a1a1a" stroke-width="1.6"/>')
parts.append(f'<polygon points="381,{customer.bottom+15} 399,{customer.bottom+15} 390,{customer.bottom+1}" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.4"/>')

# ---- generalization: Company -> Customer
parts.append(f'<polyline points="{company.cx},{company.top} {company.cx},180 510,180 510,{customer.bottom+13}" fill="none" stroke="#1a1a1a" stroke-width="1.6"/>')
parts.append(f'<polygon points="501,{customer.bottom+15} 519,{customer.bottom+15} 510,{customer.bottom+1}" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.4"/>')

# ---- association: Customer 1 -- 0..* Order
parts.append(f'<line x1="450" y1="{customer.bottom}" x2="450" y2="{order.top}" stroke="#1a1a1a" stroke-width="1.6"/>')

# ---- composition: Order <>-- OrderItem
dy = order.bottom
parts.append(f'<polygon points="450,{dy} 461,{dy+11} 450,{dy+22} 439,{dy+11}" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="1.2"/>')
parts.append(f'<line x1="450" y1="{dy+22}" x2="450" y2="{item.top}" stroke="#1a1a1a" stroke-width="1.6"/>')

# ---- association: OrderItem * -- 1 Product
midy = 636
parts.append(f'<line x1="{item.right}" y1="{midy}" x2="{product.left}" y2="{midy}" stroke="#1a1a1a" stroke-width="1.6"/>')

# ---- multiplicities
def lab(x, y, t, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="15" fill="#111">{esc(t)}</text>'

parts.append(lab(438, customer.bottom + 70, "1", "end"))
parts.append(lab(463, order.top - 10, "0..*", "start"))
parts.append(lab(437, dy + 42, "1", "end"))
parts.append(lab(437, item.top - 8, "1..*", "end"))
parts.append(lab(item.right + 8, midy - 8, "*", "start"))
parts.append(lab(product.left - 8, midy - 8, "1", "end"))

for b in (customer, person, company, order, item, product):
    parts.append(b.svg())

parts.append('</svg>')

with open("class_diagram.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("written class_diagram.svg")
