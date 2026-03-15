import random


def get_keywords(query: str):
	suggestions = [
		f"{query} tutorial",
		f"{query} for beginners",
		f"{query} examples",
		f"learn {query} online",
		f"{query} certification"
	]

	results = []
	for kw in suggestions:
		results.append({
			"keyword": kw,
			"search_volume": random.randint(500, 5000),
			"difficulty": random.randint(10, 80)
		})

	return {
		"seed": query,
		"results": results
	}