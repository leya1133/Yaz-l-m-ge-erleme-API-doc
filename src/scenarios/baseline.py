from config.settings import ORG, REPO, USER
from src.models import Input, Scenario

ORG_MISSING = "olmayan-organizasyon-12345"
OWNER_MISSING = "olmayan-kullanici-12345"
REPO_MISSING = "olmayan-depo-12345"


def org(**query):
    return Input({"org": "github"}, query)


def repo(owner="github", name="docs"):
    return Input({"owner": owner, "repo": name})


def user(name="octocat"):
    return Input({"username": name})


BASELINE = (
    Scenario("T01", ORG, "Geçerli organizasyon", (org(),), "org", "200 ve benzersiz github depoları", "REPORT_BASELINE"),
    Scenario("T02", ORG, "Bulunmayan organizasyon", (Input({"org": ORG_MISSING}),), "missing", "404 ve JSON hata mesajı", "REPORT_BASELINE", 404),
    Scenario("T03", REPO, "Geçerli depo", (repo(),), "repo", "200, github/docs ve public depo", "REPORT_BASELINE"),
    Scenario("T04", REPO, "Bulunmayan depo", (repo(name=REPO_MISSING),), "missing", "404 ve JSON hata mesajı", "REPORT_BASELINE", 404),
    Scenario("T05", USER, "Geçerli kullanıcı", (user(),), "user", "200, octocat, ID 583231 ve User", "REPORT_BASELINE"),
    Scenario("T06", USER, "Bulunmayan kullanıcı", (user(OWNER_MISSING),), "missing", "404 ve JSON hata mesajı", "REPORT_BASELINE", 404),
    Scenario("T07", USER, "Boş kullanıcı adı", (user(""),), "client", "OpenAPI required kontrolü, sıfır HTTP", "OPENAPI_CONTRACT", None, "username"),
    Scenario("T08", ORG, "Sayfa boyutu 101", (org(per_page=101),), "maximum", "Raporda 200 ve 100 kayıt", "REPORT_BASELINE"),
    Scenario("T09", ORG, "Sayfa boyutu 0", (org(per_page=0), org()), "equal_pages", "Raporda 200 ve 30 kayıt, varsayılanla sıra karşılaştırması", "REPORT_BASELINE", 200, 30),
    Scenario("T10", ORG, "Negatif sayfa", (org(page=-1), org(page=1)), "equal_pages", "Raporda 200 ve liste, ilk sayfayla ID ve sıra karşılaştırması", "REPORT_BASELINE"),
    Scenario("T11", ORG, "Public filtresi", (org(type="public"),), "filter", "200 ve private=false", "OFFICIAL_DOCUMENTATION", 200, ("private", False)),
    Scenario("T12", ORG, "Ada göre artan sıra", (org(sort="full_name", direction="asc", per_page=100),), "sort", "200 ve full_name artan", "OFFICIAL_DOCUMENTATION", 200, ("full_name", "asc")),
)
