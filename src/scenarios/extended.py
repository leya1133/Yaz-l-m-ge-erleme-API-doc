from config.settings import ORG, REPO
from src.models import Input, Scenario
from src.scenarios.baseline import OWNER_MISSING, REPO_MISSING, org, repo


def extended():
    cases = []

    def add(endpoint, title, inputs, oracle, expected, source, status=200, argument=None):
        cases.append(Scenario(f"E{len(cases)+1:02}", endpoint, title, inputs, oracle, expected, source, status, argument))

    for value in (-1, 1, 2, 30, 99, 100, 102):
        if 1 <= value <= 100:
            add(ORG, f"per_page={value}", (org(per_page=value),), "capacity",
                f"Sayfada en fazla {value} kayıt", "OFFICIAL_DOCUMENTATION", argument=value)
        else:
            add(ORG, f"per_page={value}", (org(per_page=value),), "observe",
                "Sınır dışı değer için yanıtı kaydet", "EXPLORATORY_OBSERVATION", None)

    for value in (0, 1, 2):
        add(ORG, f"page={value}", (org(page=value),), "observe" if not value else "org",
            "Sayfa sınır davranışını kaydet" if not value else "200 ve github depo listesi",
            "EXPLORATORY_OBSERVATION" if not value else "OFFICIAL_DOCUMENTATION", 200 if value else None)

    partitions = {
        "per_page": ("abc", "2.5", "true", ""),
        "page": ("abc", "1.5"),
        "type": ("invalid", "PUBLIC", "public,private", ""),
        "sort": ("invalid", ""),
        "direction": ("random", "ASC"),
    }
    for key, values in partitions.items():
        for value in values:
            add(ORG, f"{key}={value!r}", (org(**{key: value}),), "observe",
                "Reddetme / kabul davranışını ve gerçek durum kodunu kaydet", "EXPLORATORY_OBSERVATION", None)

    for endpoint, values, name in (
        (ORG, {"org": ""}, "org"),
        (REPO, {"repo": "docs"}, "owner"),
        (REPO, {"owner": "github"}, "repo"),
    ):
        add(endpoint, f"Eksik {name}", (Input(values),), "client",
            "OpenAPI required doğrulaması, sıfır HTTP", "OPENAPI_CONTRACT", None, name)

    ordering = {"sort": "full_name", "direction": "asc"}
    pages = (org(per_page=5, page=1, **ordering), org(per_page=5, page=2, **ordering),
             org(per_page=10, page=1, **ordering))
    add(ORG, "Sayfalama tutarlılığı", pages, "pagination",
        "Ayrık sayfalar, 5+5=10 sıralı birleşimi ve boyut sınırı", "LOGICAL_INVARIANT")
    add(ORG, "Varsayılan sayfa boyutu", (org(), org(per_page=30)), "equal_pages",
        "Varsayılan ve açık 30 sorgularının sıralı ID eşitliği", "OFFICIAL_DOCUMENTATION", argument=30)
    add(ORG, "Organizasyon adında harf durumu",
        tuple(Input({"org": name}, {"per_page": 5, **ordering}) for name in ("github", "GITHUB", "GitHub")),
        "equal_pages", "Üç ad varyantı aynı sıralı ID’lere erişir", "OFFICIAL_DOCUMENTATION")
    for name in ("docs", REPO_MISSING):
        add(REPO, f"Geçersiz owner + {name}", (repo(OWNER_MISSING, name),), "missing",
            "404 ve JSON hata mesajı", "OFFICIAL_DOCUMENTATION", 404)
    for kind, fork in (("forks", True), ("sources", False)):
        add(ORG, f"type={kind}", (org(type=kind),), "filter", f"fork={fork}", "OFFICIAL_DOCUMENTATION",
            argument=("fork", fork))
    for key in ("full_name", "created", "updated", "pushed"):
        field = key if key == "full_name" else f"{key}_at"
        add(ORG, f"{key} azalan", (org(sort=key, direction="desc"),), "sort",
            f"{field} sayfa içinde azalan", "OFFICIAL_DOCUMENTATION", argument=(field, "desc"))
    return tuple(cases)


EXTENDED = extended()
