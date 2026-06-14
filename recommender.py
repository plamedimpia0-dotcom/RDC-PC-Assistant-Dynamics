def get_laptops():
    return [
        {
            "brand": "Lenovo",
            "model": "Legion 5",
            "cpu": "Ryzen 7",
            "gpu": "RTX 3060",
            "ram": 16,
            "price": 1200,
            "usage": ["gaming", "dev"]
        },
        {
            "brand": "HP",
            "model": "Pavilion",
            "cpu": "Intel i5",
            "gpu": "Intel Iris",
            "ram": 8,
            "price": 600,
            "usage": ["bureautique"]
        },
        {
            "brand": "Dell",
            "model": "Inspiron 15",
            "cpu": "Intel i7",
            "gpu": "RTX 3050",
            "ram": 16,
            "price": 900,
            "usage": ["dev", "gaming"]
        }
    ]


def recommend_laptops(laptops, budget, usage):

    results = []

    for pc in laptops:

        if pc["price"] > budget:
            continue

        score = 0

        if usage in pc["usage"]:
            score += 50

        if "RTX" in pc["gpu"]:
            score += 30

        if pc["ram"] >= 16:
            score += 20
        elif pc["ram"] >= 8:
            score += 10

        if "i7" in pc["cpu"] or "Ryzen 7" in pc["cpu"]:
            score += 20
        elif "i5" in pc["cpu"] or "Ryzen 5" in pc["cpu"]:
            score += 10

        pc["score"] = score
        results.append(pc)

    results.sort(key=lambda x: x["score"], reverse=True)

    return results