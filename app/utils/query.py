def search (collection, search_term, category, fields, page, limit, sort_by, sort_order):
    conditions = []
    offset = (page -1 ) * limit
    query = {}
    if search_term:
        for field in fields:
                conditions.append({field: {"$regex": search_term, "$options": "i"}})
                query = {"$or": conditions}

    if category:
        if "category" not in query:
            query["category"] = category

    result = list(collection.find(query).skip(offset).limit(limit).sort(sort_by, sort_order))
    # print("results: ", list(result))
    return result
