from datetime import date
from src.content import build_post

def test_post_is_deterministic_and_complete():
    account = {"username":"sample","topics":[{"title":"Test","hook":"A useful hook.","points":["Point one.","Point two."],"takeaway":"A takeaway."}],"hashtags":["#test"],"call_to_action":"Follow."}
    a = build_post(account, date(2026, 12, 18))
    b = build_post(account, date(2026, 12, 18))
    assert a == b
    assert a["account"] == "sample"
    assert "A useful hook." in a["narration"]
    assert "#test" in a["caption"]
