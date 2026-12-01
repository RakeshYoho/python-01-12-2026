prices = [500, 1200, 800, 2500, 300]


def apply_discount(price, discount=10):
    return price - (price * discount / 100)


def total(*args):
    return sum(args)


def describe(**kwargs):
        print(kwargs)


print("apply_discount(1000) ->", apply_discount(1000))
print("apply_discount(1000, 25) ->", apply_discount(1000, 25))
print("total(5, 10, 15) ->", total(5, 10, 15))
#describe(name="Laptop", price=50000)

aboveT = [p for p in prices if p > 1000]
print("Above 1000:", aboveT)

gst = list(map(lambda p: round(p * 1.18, 2), prices))
print("With GST:", gst)

belowT = list(filter(lambda p: p < 1000, prices))
print("Below 1000:", belowT)