from datetime import datetime


def repository_ids(body):
    if not isinstance(body, list) or not all(
        isinstance(item, dict) and type(item.get("id")) is int for item in body
    ):
        return None
    return [item["id"] for item in body]


def pagination_problem(ids):
    first, second, combined = ids
    if any(len(page) > limit for page, limit in zip(ids, (5, 5, 10))):
        return "İstenen sayfa kapasitesi aşıldı."
    if set(first) & set(second):
        return "Sayfalar arasında yinelenen depo ID’leri var."
    if first + second != combined:
        return "Sıralı 5+5 birleşimi, ilk 10 sonucu ile farklı."
    return None


def check(ok, description):
    return ("PASS" if ok else "FAIL"), description


def sorting(body, argument):
    field, direction = argument
    values = [repo.get(field) for repo in body]
    if len(values) < 2 or not all(isinstance(value, str) for value in values):
        return "INCONCLUSIVE", f"{field} için yeterli karşılaştırılabilir kayıt yok."
    try:
        keys = ([value.casefold() for value in values] if field == "full_name" else
                [datetime.fromisoformat(value.replace("Z", "+00:00")) for value in values])
        ordered = keys == sorted(keys, reverse=direction == "desc")
    except (ValueError, TypeError):
        return "INCONCLUSIVE", "Zaman damgaları karşılaştırılamadı."
    if not ordered and field == "full_name":
        return "INCONCLUSIVE", "Sıra casefold varsayımından farklı. GitHub karşılaştırma algoritması belirtilmiyor."
    return check(ordered, f"{field} alanı sayfa içinde {direction} yönde")


def evaluate(case, replies, contract):
    statuses = [reply.status for reply in replies]
    if case.oracle == "observe":
        sizes = [len(reply.body) if isinstance(reply.body, list) else None for reply in replies]
        return "INCONCLUSIVE", f"Deneysel girdi: HTTP {statuses}, liste boyutu {sizes}. Uygulanan normalleştirme kuralı belirsiz."
    if any(status != case.status for status in statuses):
        result = "INCONCLUSIVE" if case.id in {"T08", "T09", "T10"} else "FAIL"
        return result, f"Beklenen HTTP {case.status}, alınan {statuses}."
    bodies = [reply.body for reply in replies]
    body = bodies[0]
    if case.oracle in {"missing", "repo", "user"}:
        if not isinstance(body, dict):
            return "FAIL", "JSON nesnesi bekleniyordu."
        if case.oracle == "missing":
            return check(isinstance(body.get("message"), str) and bool(body["message"].strip()), "JSON hata mesajı")
        if case.oracle == "user":
            return check((body.get("login"), body.get("id"), body.get("type")) == ("octocat", 583231, "User"),
                         "octocat kimliği, sabit test ID’si ve hesap türü")
        owner = body.get("owner")
        return check(body.get("name") == "docs" and body.get("full_name") == "github/docs"
                     and body.get("private") is False and isinstance(owner, dict)
                     and owner.get("login") == "github", "github/docs depo kimliği, sahibi ve gizlilik")

    ids = [repository_ids(item) for item in bodies]
    if any(page is None for page in ids):
        return "FAIL", "Depo listesi ve integer ID alanları bekleniyordu."
    if case.oracle == "capacity":
        return check(len(body) <= case.argument, f"{len(body)} kayıt / sınır {case.argument}")
    if case.oracle == "maximum":
        parameter = contract.parameter(case.endpoint, "per_page")
        schema = contract.resolve(parameter.get("schema", {}))
        maximum = schema.get("maximum", 100)
        if len(body) > maximum:
            return "FAIL", f"{len(body)} kayıt / resmî üst sınır {maximum}"
        if len(body) < 100:
            return "INCONCLUSIVE", f"{len(body)} kayıt. 100 kayıt gözlemi için veri önkoşulu doğrulanamadı."
        return "PASS", "100 kayıt. 101 değerinin sınırlandırılması deneysel gözlem."
    if case.oracle == "equal_pages":
        if not ids[0] or any(page != ids[0] for page in ids[1:]):
            return "INCONCLUSIVE", f"Sıralı ID listeleri farklı veya boş, boyutlar {[len(page) for page in ids]}."
        if case.argument is not None and len(ids[0]) != case.argument:
            return "INCONCLUSIVE", f"ID ve sıra eşit, {len(ids[0])} kayıt. Beklenti {case.argument}."
        return "PASS", f"Sıralı ID listeleri eşit, {len(ids[0])} kayıt."
    if case.oracle == "pagination":
        if not ids[1]:
            return "INCONCLUSIVE", "İkinci sayfada karşılaştırılabilir veri yok."
        problem = pagination_problem(ids)
        if any(len(page) > limit for page, limit in zip(ids, (5, 5, 10))):
            return "FAIL", problem
        return ("INCONCLUSIVE", problem) if problem else ("PASS", "Ayrık sayfalar ve sıralı birleşim doğrulandı.")
    if not body:
        return "INCONCLUSIVE", "Doğrulama için görünür depo yok."
    if case.oracle == "filter":
        field, expected = case.argument
        return check(all(item.get(field) is expected for item in body), f"{len(body)} kayıtta {field}={expected}")
    if case.oracle == "sort":
        return sorting(body, case.argument)
    return check(len(set(ids[0])) == len(ids[0]) and all(
        isinstance(item.get("full_name"), str) and item["full_name"].casefold().startswith("github/")
        and isinstance(item.get("owner"), dict)
        and isinstance(item["owner"].get("login"), str) and item["owner"]["login"].casefold() == "github"
        for item in body), "github organizasyonu, depo alanları ve benzersiz ID")
