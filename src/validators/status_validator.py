def response_key(responses, status):
    for key in (str(status), f"{status // 100}XX", "default"):
        if key in responses:
            return key
    return None
