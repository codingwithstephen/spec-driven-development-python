"""One test per requirement in SPEC.md, so a failure names the rule that was broken."""
import pytest

from splitit import store

DINNER = {"description": "Dinner", "amount": 9000, "currency": "EUR", "paid_by": "Ana"}


def trip(site, name="Trip", members=("Ana", "Ben", "Cy"), **expense):
    group = site.post("/groups", json={"name": name, "members": list(members)}).json()["id"]
    site.post(f"/groups/{group}/expenses", json=DINNER | expense)
    return group


def test_r1_health_tells_the_truth(stranger, data):
    healthy = stranger.get("/health")
    assert (healthy.status_code, healthy.json()["version"]) == (200, "v7")
    data.write_text("this is not a database, but it is long enough to look like a file with something in it " * 20)
    assert stranger.get("/health").status_code == 503


def test_r2_everything_else_needs_the_password(app_module, stranger, data):
    assert stranger.get("/groups/1").status_code == 401
    assert stranger.get("/groups/1", auth=("friend", "wrong password")).status_code == 401
    assert stranger.post("/groups", json={"name": "Trip", "members": ["Ana"]}).status_code == 401
    assert all(stranger.get(page).status_code in (401, 404) for page in ("/docs", "/redoc", "/openapi.json"))
    for password in ("", "short"):
        with pytest.raises(ValueError):
            app_module.create_app(data, password, "v7")


def test_r3_the_page_shows_the_group(site):
    page = site.get(f"/groups/{trip(site)}")
    assert page.headers["content-type"].startswith("text/html")
    for text in ("Trip", "Dinner", "90.00 EUR", "-30.00 EUR", "Ben pays Ana 30.00 EUR"):
        assert text in page.text


def test_r4_html_in_a_name_never_runs(site):
    trick = "<script>alert('hello')</script>"
    group = trip(site, name=trick, members=[trick, "Ben"], description=trick, paid_by=trick)
    page = site.get(f"/groups/{group}").text
    assert "<script" not in page
    assert "&lt;script&gt;" in page


def test_r5_visitors_never_see_the_details(site, data, caplog):
    group = trip(site)
    data.write_text("this is not a database, but it is long enough to look like a file with something in it " * 20)
    broken = site.get(f"/groups/{group}")
    assert (broken.status_code, broken.text) == (500, "Something went wrong")
    assert "file is not a database" in caplog.text


def test_r6_a_new_release_keeps_the_data(release, source, tmp_path):
    live = tmp_path / "live"
    assert release.ship(live, "v1", source)
    db = store.open_store(release.data_path(live))
    store.create_group(db, "Trip", ["Ana", "Ben"])
    db.close()
    assert release.ship(live, "v2", source)
    assert store.member_names(store.open_store(release.data_path(live)), 1) == ["Ana", "Ben"]


def test_r7_a_broken_release_never_goes_live(release, source, tmp_path):
    live = tmp_path / "live"
    assert release.ship(live, "v1", source)
    (source / "splitit" / "store.py").write_text("raise RuntimeError('oops')")
    assert not release.ship(live, "v2", source)
    assert release.live(live) == "v1"


def test_r8_rollback_keeps_todays_data(release, source, tmp_path):
    live = tmp_path / "live"
    release.ship(live, "v1", source)
    release.ship(live, "v2", source)
    db = store.open_store(release.data_path(live))
    store.create_group(db, "Trip", ["Ana", "Ben"])
    db.close()
    assert release.rollback(live) == release.live(live) == "v1"
    assert store.member_names(store.open_store(release.data_path(live)), 1) == ["Ana", "Ben"]
