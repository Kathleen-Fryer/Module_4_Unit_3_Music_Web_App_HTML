from playwright.sync_api import Page, expect

# Tests for your routes go here

def test_get_albums(page, test_web_address, db_connection):
    db_connection.seed("seeds/music_library.sql")
    page.goto(f'http://{test_web_address}/albums')
    h2_tags = page.locator("h2")
    paragraph_tags = page.locator("p")
    expect(paragraph_tags).to_have_text([
        "Released: 1989",
        "Released: 1988",
        "Released: 1974",
        "Released: 1980",
        "Released: 1990",
        "Released: 2019",
        "Released: 2020",
        "Released: 1965",
        "Released: 1978",
        "Released: 1971",
        "Released: 1982",
        "Released: 1973"
    ])
    expect(h2_tags).to_have_text([
        "Doolittle",
        "Surfer Rosa",
        "Waterloo",
        "Super Trouper",
        "Bossanova",
        "Lover",
        "Folklore",
        "I Put a Spell on You",
        "Baltimore",
        "Here Comes the Sun",
        "Fodder on My Wings",
        "Ring Ring"
    ])

def test_get_albums_by_id(page, test_web_address, db_connection):
    db_connection.seed("seeds/music_library.sql")
    page.goto(f'http://{test_web_address}/albums/1')
    heading_tags = page.locator("h1")
    paragraph_tags = page.locator("p")
    expect(heading_tags).to_have_text([
        "Doolittle"
    ])
    expect(paragraph_tags).to_have_text([
        "Release year: 1989",
        "Artist: Pixies"
    ])
  