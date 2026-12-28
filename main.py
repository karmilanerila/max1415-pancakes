import os

ENTRY = (
    "250g flour:300ml buttermilk,2tsp baking powder,.5tsp soda,1 egg,40g butter,.5tsp salt; "
    "rest 10min; 180C pan; flip when bubbles pop,edges set; "
    "dust 1tsp raw sugar on wet top pre-flip for caramel lace."
)

def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
