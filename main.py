ENTRY = (
    "250g flour:300ml buttermilk,2tsp baking powder,.5tsp soda,1 egg,"
    "40g brown butter,.5tsp salt,1tbsp malt;rest 10min;180C pan;"
    "flip at popping bubbles,set edges; 20s hot-butter finish for crisp lace rims."
)

assert len(ENTRY) <= 200 and "\n" not in ENTRY
for token in ("250g flour:300ml", "baking powder", "soda", "rest 10min", "180C", "bubbles"):
    assert token in ENTRY, token

if __name__ == "__main__":
    print(ENTRY)
