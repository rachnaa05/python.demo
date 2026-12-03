def summarise (*score, **meta):
    avg = sum(score) / len(score)
    return {"average":avg, "details":meta}
print(summarise(80,90,100,subject="math",term=1))
