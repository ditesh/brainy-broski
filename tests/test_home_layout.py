"""Home page: picking a challenge stays in view; the fun extras sit in a side column."""
import re


def test_picker_links_keep_the_scroll_position(child_client, papers):
    html = child_client.get("/practice").text
    pills = re.findall(r'<a class="pill"[^>]*>', html)
    assert pills and all("data-keep-scroll" in a for a in pills)
    assert "bb-keep-scroll" in html          # the script that puts the page back where it was


def test_extras_sit_in_the_side_column(child_client, db, child, papers):
    html = child_client.get("/practice").text
    side = html[html.index('class="home-side"'):html.index('class="home-main"')]
    main = html[html.index('class="home-main"'):]
    for part in ("mission-hero", "goal-card", "brain-break"):
        assert part in side, part
    assert 'id="pick"' in main and "mission-hero" not in main


def test_wonder_leads_the_main_column(child_client, db, child, junior_paper):
    from app.practice.service import start_attempt
    start_attempt(db, child, junior_paper, "practice", [1])       # so "Carry on" shows
    html = child_client.get("/practice").text
    main = html[html.index('class="home-main"'):]
    assert 'id="wonder"' in main and 'id="wonder"' not in html[:html.index('class="home-main"')]
    assert main.index('id="wonder"') < main.index("Carry on where you left off") < main.index('id="pick"')
    assert "Learn more here" in main and "Why does it work?" not in html


def test_home_column_is_wider(child_client):
    css = open("app/static/app.css").read()
    assert ".home-layout" in css and "grid-template-columns" in css.split(".home-layout", 1)[1]
