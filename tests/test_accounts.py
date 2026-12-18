from src.content import load_accounts, generate_for_account

def test_both_accounts_have_daily_topics():
    usernames = {a["username"] for a in load_accounts()["accounts"]}
    assert usernames == {"watch.ai.work","talkwithjakati"}
    for username in usernames:
        post = generate_for_account(username)
        assert post["hook"]
        assert len(post["points"]) >= 2
        assert post["caption"]
