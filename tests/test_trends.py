from src.trends import parse_trends

def test_parse_trends_ranks_niche_matches():
    xml = """<rss><channel>
      <item><title>AI productivity tools</title></item>
      <item><title>Celebrity news today</title></item>
      <item><title>AI work automation</title></item>
    </channel></rss>"""
    result = parse_trends(xml, "AI tools and productivity at work")
    assert result[0]["title"] == "AI productivity tools"
    assert result[0]["niche_match"] > 0
    assert len(result) == 3

def test_parse_trends_handles_empty_feed():
    assert parse_trends("<rss><channel /></rss>", "personal growth") == []
